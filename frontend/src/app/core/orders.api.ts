import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_URL } from './api-config';
import { OrderDetail, OrderSummary } from './models';

@Injectable({ providedIn: 'root' })
export class OrdersApi {
  private readonly http = inject(HttpClient);

  list(): Observable<OrderSummary[]> {
    return this.http.get<OrderSummary[]>(`${API_URL}/orders`);
  }

  get(id: number): Observable<OrderDetail> {
    return this.http.get<OrderDetail>(`${API_URL}/orders/${id}`);
  }
}
