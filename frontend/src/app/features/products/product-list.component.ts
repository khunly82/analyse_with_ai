import { Component, OnInit, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router';

import { Product } from '../../core/models';
import { ProductsApi } from '../../core/products.api';
import { MoneyPipe } from '../../shared/money.pipe';

@Component({
  selector: 'app-product-list',
  standalone: true,
  imports: [RouterLink, MoneyPipe],
  template: `
    <h1>Produits</h1>
    <input
      type="search"
      placeholder="Rechercher un produit (Entrée)"
      (keyup.enter)="search($any($event.target).value)"
    />
    <ul class="cards">
      @for (product of products(); track product.id) {
        <li>
          <a [routerLink]="['/products', product.id]">{{ product.name }}</a>
          <span>{{ product.price_cents | money }}</span>
        </li>
      } @empty {
        <li>Aucun produit.</li>
      }
    </ul>
  `,
})
export class ProductListComponent implements OnInit {
  private readonly api = inject(ProductsApi);

  readonly products = signal<Product[]>([]);

  ngOnInit(): void {
    this.api.list().subscribe((products) => this.products.set(products));
  }

  search(query: string): void {
    const request = query.trim() ? this.api.search(query.trim()) : this.api.list();
    request.subscribe((products) => this.products.set(products));
  }
}
