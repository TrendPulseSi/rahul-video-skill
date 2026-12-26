import fs from 'fs';import {chromium} from 'playwright';
const root='/opt/pw-browsers';const local=fs.existsSync(root)?fs.readdirSync(root).filter(d=>/^chromium-\d+$/.test(d)).map(d=>`${root}/${d}/chrome-linux64/chrome`).find(p=>fs.existsSync(p)):null;
export const CHROME=process.env.CHROME||local||['/usr/bin/google-chrome','/usr/bin/chromium'].find(p=>fs.existsSync(p))||chromium.executablePath();
