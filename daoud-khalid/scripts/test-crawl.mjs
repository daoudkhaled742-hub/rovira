// Visits the site the way search and AI crawlers do, without JavaScript.
// Run: npm run test:crawl -- https://your-domain.com   (or a local preview address)
const target = new URL(process.argv[2] ?? 'http://localhost:4321');
const base = target.origin;
const folder = target.pathname.replace(/\/$/, '');
const bots = {
  Googlebot: 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
  Bingbot: 'Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)',
  'OAI-SearchBot': 'Mozilla/5.0 (compatible; OAI-SearchBot/1.3; +https://openai.com/searchbot)',
  'ChatGPT-User': 'Mozilla/5.0 (compatible; ChatGPT-User/1.0; +https://openai.com/bot)',
  'Claude-SearchBot': 'Mozilla/5.0 (compatible; Claude-SearchBot/1.0)',
  'Claude-User': 'Mozilla/5.0 (compatible; Claude-User/1.0)',
  PerplexityBot: 'Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)',
  'Google-Extended': null, // a robots.txt name only; it never visits by itself
};
const problems = [];

/** robots.txt groups, matched as crawlers do: own name first, else "*"; longest rule wins, Allow on ties. */
function parse(text) {
  const groups = [];
  let open = false;
  for (const line of text.split('\n')) {
    const [, key, value] = line.replace(/#.*/, '').match(/^\s*([\w-]+)\s*:\s*(.*?)\s*$/) ?? [];
    if (!key) continue;
    if (/^user-agent$/i.test(key)) {
      if (!open) groups.push({ agents: [], rules: [] });
      groups.at(-1).agents.push(value.toLowerCase());
      open = true;
    } else if (/^(dis)?allow$/i.test(key)) {
      open = false;
      if (value) groups.at(-1)?.rules.push({ allow: /^allow$/i.test(key), path: value });
    }
  }
  return (bot, path) => {
    const own = groups.filter((g) => g.agents.includes(bot.toLowerCase()));
    const rules = (own.length ? own : groups.filter((g) => g.agents.includes('*'))).flatMap((g) => g.rules);
    const hit = rules.filter((r) => path.startsWith(r.path)).sort((a, b) => b.path.length - a.path.length || b.allow - a.allow)[0];
    return hit ? hit.allow : true;
  };
}

const robots = await fetch(`${base}/robots.txt`);
// A missing robots.txt allows everything. That is normal on a shared host such as github.io.
if (robots.status === 404 && folder) console.log('No robots.txt at the host root: every crawler is allowed');
else if (robots.status !== 200) problems.push(`robots.txt: ${robots.status}`);
const allowed = parse(robots.ok ? await robots.text() : '');
const sitemap = await (await fetch(`${base}${folder}/sitemap.xml`)).text();
const paths = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname);
if (!paths.length) problems.push('sitemap.xml is empty: the site is still in setup mode (no domain set)');

for (const [bot, agent] of Object.entries(bots)) {
  let good = 0;
  if (robots.ok && allowed(bot, '/admin/')) problems.push(`${bot}: /admin/ is not excluded`);
  await Promise.all(paths.map(async (path) => {
    if (!allowed(bot, path)) return problems.push(`${bot}: robots.txt blocks ${path}`);
    if (!agent) return good++;
    const res = await fetch(base + path, { headers: { 'User-Agent': agent }, redirect: 'manual' });
    const html = await res.text();
    const meta = html.match(/<meta name="robots" content="([^"]*)"/)?.[1] ?? '';
    const text = html.replace(/<(script|style)[\s\S]*?<\/\1>/g, '').replace(/<[^>]+>/g, ' ');
    if (res.status !== 200) problems.push(`${bot}: ${path} answered ${res.status}`);
    else if (/noindex|nosnippet/.test(meta + (res.headers.get('x-robots-tag') ?? ''))) problems.push(`${bot}: ${path} is noindex or nosnippet`);
    else if (!/داود خالد|Daoud Khalid/.test(text)) problems.push(`${bot}: ${path} has no readable name without JavaScript`);
    else good++;
  }));
  console.log(`${good === paths.length && good ? '✓' : '✗'} ${bot}: ${good}/${paths.length} pages`);
}
if (problems.length) { console.error([...new Set(problems)].join('\n')); process.exit(1); }
console.log('All crawlers can read every page in the sitemap');
