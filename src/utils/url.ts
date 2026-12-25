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
