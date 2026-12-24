// Builds the site into ../daoud, which GitHub Pages serves for free at /rovira/daoud/.
import { execSync } from 'node:child_process';
import { cpSync, rmSync } from 'node:fs';

const env = { ...process.env, BASE_PATH: '/rovira/daoud', OUT_DIR: '../daoud' };
execSync('npx astro build --outDir dist-github', { stdio: 'inherit', env });
rmSync('../daoud', { recursive: true, force: true });
// Crawlers read robots.txt only at the root of a host, and this copy has no working dashboard.
const skip = /dist-github\/(admin|_headers|robots\.txt)/;
cpSync('dist-github', '../daoud', { recursive: true, filter: (path) => !skip.test(path) });
execSync('npm test', { stdio: 'inherit', env });
