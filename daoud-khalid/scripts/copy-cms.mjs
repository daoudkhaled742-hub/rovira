// Serves the main dashboard program from our own domain, pinned by package-lock.json.
// The dashboard still loads some optional parts and fonts from public CDNs; the public site never does.
import { cpSync } from 'node:fs';
const from = 'node_modules/@sveltia/cms/dist';
cpSync(`${from}/sveltia-cms.js`, 'public/admin/sveltia-cms.js');
