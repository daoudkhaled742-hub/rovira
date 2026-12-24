import { absolute, base, launched } from '../lib/site';

/**
 * Crawlers named explicitly so their access is a stated decision. A crawler that finds its own
 * name ignores the "*" group, so both groups must carry the same rules.
 * GPTBot and ClaudeBot collect training data: remove them here and give them "Disallow: /" to opt out.
 */
const named = [
  'Googlebot', 'Google-Extended', 'Bingbot', 'OAI-SearchBot', 'ChatGPT-User', 'GPTBot',
  'Claude-SearchBot', 'Claude-User', 'ClaudeBot', 'PerplexityBot', 'Applebot',
];
const rules = ['Allow: /', 'Disallow: /admin/'];

// In setup mode pages stay crawlable on purpose: crawlers must be able to read their "noindex" tag.
export const GET = () =>
  new Response([
    'User-agent: *', ...rules, '',
    ...named.map((bot) => `User-agent: ${bot}`), ...rules, '',
    ...(launched ? [`Sitemap: ${absolute(`${base}/sitemap.xml`)}`, ''] : []),
  ].join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
