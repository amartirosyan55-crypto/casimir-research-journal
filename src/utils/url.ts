export function withBase(path: string): string {
  const base = import.meta.env.BASE_URL || '/';
  const cleanBase = base.endsWith('/') ? base.slice(0, -1) : base;
  const cleanPath = path.startsWith('/') ? path : `/${path}`;
  return `${cleanBase}${cleanPath}` || '/';
}

export function formatDate(date: Date): string {
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    timeZone: 'UTC',
  });
}

export function formatShortDate(date: Date): string {
  return date.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    timeZone: 'UTC',
  });
}

/**
 * Computes ISO-8601 week string (e.g. "2026-W52") in UTC.
 */
export function getIsoWeek(date: Date): string {
  const d = new Date(Date.UTC(date.getUTCFullYear(), date.getUTCMonth(), date.getUTCDate()));
  const dayNum = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(d.getUTCFullYear(), 0, 1));
  const weekNo = Math.ceil(((d.getTime() - yearStart.getTime()) / 86400000 + 1) / 7);
  return `${d.getUTCFullYear()}-W${String(weekNo).padStart(2, '0')}`;
}

export function statusLabel(status: string): string {
  const labels: Record<string, string> = {
    'survey-queued': 'Survey Queued',
    'surveying': 'Surveying',
    'active': 'Active',
    'proposed': 'Proposed',
    'completed': 'Completed',
    'published': 'Published',
    'paused': 'Paused',
    'idea': 'Idea',
    'formulated': 'Formulated',
    'numerically-tested': 'Numerically Tested',
    'analytically-derived': 'Analytically Derived',
    'literature-checked': 'Literature Checked',
    'refuted': 'Refuted',
    'read': 'Read',
    'verified': 'Verified',
    'skimmed': 'Skimmed',
    'queued': 'Queued',
  };
  return labels[status] ?? status;
}
