import { defineConfig } from 'astro/config';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

const rawBase = process.env.BASE_PATH || '/';
const normalizedBase = rawBase.endsWith('/') ? rawBase : `${rawBase}/`;
const siteUrl = process.env.SITE_URL || 'https://example.github.io';

/**
 * Rewrites root-relative markdown links (e.g. /projects/01-rindler-dirac)
 * so they work seamlessly both on GitHub Pages subpaths (/repo-name/...)
 * and at root (/) once a custom domain is attached.
 */
function remarkBaseLinks() {
  return (tree) => {
    if (normalizedBase === '/') return;
    const prefix = normalizedBase.slice(0, -1);
    const visit = (node) => {
      if ((node.type === 'link' || node.type === 'image') && typeof node.url === 'string') {
        if (node.url.startsWith('/') && !node.url.startsWith('//') && !node.url.startsWith(normalizedBase)) {
          node.url = `${prefix}${node.url}`;
        }
      }
      if (Array.isArray(node.children)) {
        for (const child of node.children) visit(child);
      }
    };
    visit(tree);
  };
}

export default defineConfig({
  site: siteUrl,
  base: normalizedBase,
  markdown: {
    remarkPlugins: [remarkMath, remarkBaseLinks],
    rehypePlugins: [rehypeKatex],
    shikiConfig: {
      theme: 'github-dark-dimmed',
    },
  },
});
