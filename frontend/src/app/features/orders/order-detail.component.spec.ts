import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';

import { OrderDetail } from '../../core/models';
import { OrderDetailComponent } from './order-detail.component';

const order: OrderDetail = {
  id: 7,
  customer_name: 'Alice Dupont',
  created_at: '2026-12-01T10:00:00Z',
  status: 'confirmed',
  billing_country: 'BE',
  shipping_country: 'BE',
  discount_percent: 0,
  items: [
    {
      product_id: 1,
      product_name: 'Cahier A5',
      quantity: 2,
      unit_price_cents: 450,
      line_total_cents: 900,
    },
  ],
  subtotal_cents: 900,
  discount_cents: 0,
  vat_cents: 189,
  total_cents: 1089,
};

describe('OrderDetailComponent', () => {
  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting(), provideRouter([])],
    });
  });

  it('affiche la commande et son article principal', () => {
    const fixture = TestBed.createComponent(OrderDetailComponent);
    fixture.componentRef.setInput('id', '7');
    fixture.detectChanges();

    TestBed.inject(HttpTestingController).expectOne('http://localhost:8000/api/orders/7').flush(order);
    fixture.detectChanges();

    const text = (fixture.nativeElement as HTMLElement).textContent ?? '';
    expect(text).toContain('Commande #7');
    expect(text).toContain('Article principal : Cahier A5');
  });
});
