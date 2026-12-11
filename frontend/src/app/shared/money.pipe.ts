import { Pipe, PipeTransform } from '@angular/core';

const formatter = new Intl.NumberFormat('fr-BE', { style: 'currency', currency: 'EUR' });

/** Affiche un montant en centimes (entier) sous forme « 12,34 € ». */
@Pipe({ name: 'money', standalone: true })
export class MoneyPipe implements PipeTransform {
  transform(cents: number): string {
    return formatter.format(cents / 100);
  }
}
