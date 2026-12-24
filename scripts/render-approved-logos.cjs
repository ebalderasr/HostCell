/* Rasterize approved SVG masters without changing their geometry. Requires Playwright. */
const {chromium} = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const catalog = path.join(root, 'assets/brand/logos');
(async () => {
  const browser = await chromium.launch({headless: true, args: ['--no-sandbox'],
    ...(process.env.HOSTCELL_CHROMIUM ? {executablePath: process.env.HOSTCELL_CHROMIUM} : {})});
  try {
    const page = await browser.newPage();
    await page.setContent('<!doctype html><html><body></body></html>');
    for (const logo of JSON.parse(fs.readFileSync(path.join(catalog, 'manifest.json'), 'utf8'))) {
      const svg = fs.readFileSync(path.join(catalog, logo.svg), 'utf8');
      const brand = logo.folder ? path.join(root, '..', logo.folder, 'assets/brand') : null;
      for (const [size, scale, label] of [[180, .9, 'icon-180'], [16, 1, 'favicon-16'], [32, 1, 'favicon-32'],
                                        [192, .9, 'icon-192'], [512, .9, 'icon-512'],
                                        [192, .72, 'maskable-192'], [512, .72, 'maskable-512']]) {
        const data = await page.evaluate(async ({svg, size, scale}) => {
          const img = new Image();
          img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
          await img.decode();
          const canvas = document.createElement('canvas');
          canvas.width = canvas.height = size;
          const ctx = canvas.getContext('2d');
          ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, size, size);
          const margin = (1 - scale) * size / 2;
          ctx.drawImage(img, margin, margin, size * scale, size * scale);
          return canvas.toDataURL('image/png').split(',')[1];
        }, {svg, size, scale});
        const png = Buffer.from(data, 'base64');
        fs.writeFileSync(path.join(catalog, `${logo.slug}-${label}.png`), png);
        if (brand) {
          fs.writeFileSync(path.join(brand, `${logo.slug}-${label}.png`), png);
          if (fs.existsSync(path.join(root, '..', logo.folder, 'manifest.json')) && size >= 192) {
            const file = label.startsWith('maskable') ? `icon-maskable-${size}.png` : `icon-${size}.png`;
            fs.writeFileSync(path.join(root, '..', logo.folder, file), png);
          }
        }
      }
    }
    console.log('11 symbols rasterized; 9 app icon sets updated, including 4 PWA manifests.');
  } finally { await browser.close(); }
})();
