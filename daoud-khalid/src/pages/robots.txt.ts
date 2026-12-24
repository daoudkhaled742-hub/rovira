import { absolute, launched } from '../lib/site';

// In setup mode pages stay crawlable on purpose: crawlers must be able to read their "noindex" tag.
export const GET = () =>
  new Response(['User-agent: *', 'Disallow: /admin/', '', ...(launched ? [`Sitemap: ${absolute('/sitemap.xml')}`, ''] : [])].join('\n'), {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
