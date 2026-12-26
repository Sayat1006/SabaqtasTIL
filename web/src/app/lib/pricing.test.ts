import { describe, expect, it } from 'vitest';
import { hasPrices, priceOf, rowNow, separateSum, type PriceRow } from './pricing';

const r = (course: string, price: number | null, sale_price: number | null = null, sale_until: string | null = null): PriceRow => ({ plan: 'year', course, price, sale_price, sale_until });
describe('баға', () => {
  const rows = [r('til-5', 100), r('adebiet-5', 80), r('all', 150)];
  it('жеке пән', () => expect(priceOf(rows, 'year', ['til-5'])).toBe(100));
  it('бәрі бірге — жиынтық баға', () => { expect(priceOf(rows, 'year', ['til-5', 'adebiet-5'])).toBe(150); expect(separateSum(rows, 'year')).toBe(180); });
  it('жиынтық баға жоқ болса — қосындысы', () => expect(priceOf(rows.slice(0, 2), 'year', ['til-5', 'adebiet-5'])).toBe(180));
  it('жеңілдік мерзімі', () => { expect(rowNow(r('til-5', 100, 60, '2000-01-01')).now).toBe(100); expect(rowNow(r('til-5', 100, 60, '2999-01-01'))).toMatchObject({ now: 60, old: 100 }); });
  it('баға қойылмаса', () => expect(hasPrices([r('til-5', null)], 'year')).toBe(false));
});
