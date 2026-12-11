import { Component, OnInit, inject, input, signal } from '@angular/core';
import { DomSanitizer, SafeHtml } from '@angular/platform-browser';
import { RouterLink } from '@angular/router';

import { Product } from '../../core/models';
import { ProductsApi } from '../../core/products.api';
import { MoneyPipe } from '../../shared/money.pipe';

@Component({
  selector: 'app-product-detail',
  standalone: true,
  imports: [RouterLink, MoneyPipe],
  template: `
    <a routerLink="/products">← Produits</a>
    @if (product(); as p) {
      <h1>{{ p.name }}</h1>
      <p class="price">{{ p.price_cents | money }}</p>
      <div class="description" [innerHTML]="description()"></div>
    } @else {
      <p>Chargement…</p>
    }
  `,
})
export class ProductDetailComponent implements OnInit {
  readonly id = input.required<string>();

  private readonly api = inject(ProductsApi);
  private readonly sanitizer = inject(DomSanitizer);

  readonly product = signal<Product | null>(null);
  readonly description = signal<SafeHtml>('');

  ngOnInit(): void {
    this.api.get(Number(this.id())).subscribe((product) => {
      this.product.set(product);
      this.description.set(this.sanitizer.bypassSecurityTrustHtml(product.description));
    });
  }
}
