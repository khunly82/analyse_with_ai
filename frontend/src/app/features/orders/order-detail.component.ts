import { DatePipe } from '@angular/common';
import { Component, OnInit, computed, inject, input, signal } from '@angular/core';
import { RouterLink } from '@angular/router';

import { OrderDetail } from '../../core/models';
import { OrdersApi } from '../../core/orders.api';
import { MoneyPipe } from '../../shared/money.pipe';

@Component({
  selector: 'app-order-detail',
  standalone: true,
  imports: [RouterLink, DatePipe, MoneyPipe],
  template: `
    <a routerLink="/orders">← Commandes</a>
    @if (order(); as o) {
      <h1>Commande #{{ o.id }}</h1>
      <p>
        {{ o.customer_name }} · {{ o.created_at | date: 'dd/MM/yyyy HH:mm' }} · {{ o.status }}
      </p>
      <p>Facturation : {{ o.billing_country }} · Livraison : {{ o.shipping_country }}</p>
      <p>Article principal : {{ mainItem() }}</p>

      <table>
        <thead>
          <tr>
            <th>Produit</th>
            <th>Qté</th>
            <th>Prix unitaire</th>
            <th>Total ligne</th>
          </tr>
        </thead>
        <tbody>
          @for (item of o.items; track item.product_id) {
            <tr>
              <td>{{ item.product_name }}</td>
              <td>{{ item.quantity }}</td>
              <td>{{ item.unit_price_cents | money }}</td>
              <td>{{ item.line_total_cents | money }}</td>
            </tr>
          }
        </tbody>
      </table>

      <dl class="totals">
        <dt>Sous-total</dt>
        <dd>{{ o.subtotal_cents | money }}</dd>
        <dt>Remise ({{ o.discount_percent }} %)</dt>
        <dd>− {{ o.discount_cents | money }}</dd>
        <dt>TVA</dt>
        <dd>{{ o.vat_cents | money }}</dd>
        <dt>Total</dt>
        <dd>
          <strong>{{ o.total_cents | money }}</strong>
        </dd>
      </dl>
    } @else {
      <p>Chargement…</p>
    }
  `,
})
export class OrderDetailComponent implements OnInit {
  readonly id = input.required<string>();

  private readonly api = inject(OrdersApi);

  readonly order = signal<OrderDetail | null>(null);
  readonly mainItem = computed(() => this.order()?.items[0].product_name);

  ngOnInit(): void {
    this.api.get(Number(this.id())).subscribe((order) => this.order.set(order));
  }
}
