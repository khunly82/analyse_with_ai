import { MoneyPipe } from './money.pipe';

describe('MoneyPipe', () => {
  const pipe = new MoneyPipe();

  it('formate des centimes en euros', () => {
    expect(pipe.transform(1234).replace(/\s/g, ' ')).toBe('12,34 €');
  });

  it('formate zéro', () => {
    expect(pipe.transform(0).replace(/\s/g, ' ')).toBe('0,00 €');
  });
});
