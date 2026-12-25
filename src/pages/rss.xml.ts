import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import type { APIContext } from 'astro';
import { withBase } from '../utils/url';

export async function GET(context: APIContext) {
  const entries = (await getCollection('journal')).sort(
    (a, b) => b.data.date.getTime() - a.data.date.getTime()
  );

  return rss({
    title: 'Casimir Research Notebook — Daily Journal',
    description:
      'Daily progress on the Casimir effect in curved spacetimes and nontrivial topology.',
    site: context.site ?? 'https://example.github.io',
    items: entries.map((entry) => ({
      title: entry.data.title,
      pubDate: entry.data.date,
      description: entry.data.summary,
      link: withBase(`/journal/${entry.id}`),
    })),
  });
}
