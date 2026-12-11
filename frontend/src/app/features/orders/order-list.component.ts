import { DatePipe } from '@angular/common';
import { Component, OnInit, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { interval } from 'rxjs';

import { OrderSummary } from '../../core/models';
import { OrdersApi } from '../../core/orders.api';
import { MoneyPipe } from '../../shared/money.pipe';

@Component({
  selector: 'app-order-list',
  standalone: true,
  imports: [RouterLink, DatePipe, MoneyPipe],
  template: `
    <h1>Commandes</h1>
    @if (lastRefresh(); as refreshed) {
      <p class="muted">Actualisé à {{ refreshed | date: 'HH:mm:ss' }}</p>
    }
    @if (loading()) {
      <p>Chargement…</p>
    } @else {
      <table>
        <thead>
          <tr>
            <th>N°</th>
            <th>Client</th>
            <th>Date</th>
            <th>Articles</th>
            <th>Total</th>
          </tr>
        </thead>
        <tbody>
          @for (order of orders(); track order.id) {
            <tr>
              <td>
                <a [routerLink]="['/orders', order.id]">#{{ order.id }}</a>
              </td>
              <td>{{ order.customer_name }}</td>
              <td>{{ order.created_at | date: 'dd/MM/yyyy' }}</td>
              <td>{{ order.item_count }}</td>
              <td>{{ order.total_cents | money }}</td>
            </tr>
          }
        </tbody>
      </table>
    }
  `,
})
export class OrderListComponent implements OnInit {
  private readonly api = inject(OrdersApi);

  readonly orders = signal<OrderSummary[]>([]);
  readonly loading = signal(true);
  readonly lastRefresh = signal<Date | null>(null);

  ngOnInit(): void {
    this.load();
    interval(10_000).subscribe(() => this.load());
  }

  private load(): void {
    this.api.list().subscribe((orders) => {
      this.orders.set(orders);
      this.loading.set(false);
      this.lastRefresh.set(new Date());
    });
  }
}
