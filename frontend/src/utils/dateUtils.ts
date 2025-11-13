const units: Array<[Intl.RelativeTimeFormatUnit, number]> = [
  ['year', 60 * 60 * 24 * 365],
  ['month', 60 * 60 * 24 * 30],
  ['week', 60 * 60 * 24 * 7],
  ['day', 60 * 60 * 24],
  ['hour', 60 * 60],
  ['minute', 60],
  ['second', 1],
];

const rtf = new Intl.RelativeTimeFormat('ko', { numeric: 'auto' });

const toDate = (value: Date | number | string): Date => {
  if (value instanceof Date) {
    return value;
  }

  const parsed = new Date(value);

  if (Number.isNaN(parsed.getTime())) {
    throw new Error('Invalid date value provided to formatRelativeTime.');
  }

  return parsed;
};

export const formatRelativeTime = (value: Date | number | string): string => {
  const target = toDate(value);
  const now = new Date();
  const diffInSeconds = Math.round((target.getTime() - now.getTime()) / 1000);

  for (const [unit, unitSeconds] of units) {
    const delta = Math.trunc(diffInSeconds / unitSeconds);
    if (Math.abs(delta) >= (unit === 'second' ? 0 : 1)) {
      return rtf.format(delta, unit);
    }
  }

  return rtf.format(0, 'second');
};

