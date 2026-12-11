import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_URL } from './api-config';
import { Product } from './models';

@Injectable({ providedIn: 'root' })
export class ProductsApi {
  private readonly http = inject(HttpClient);

  list(): Observable<Product[]> {
    return this.http.get<Product[]>(`${API_URL}/products`);
  }

  search(query: string): Observable<Product[]> {
    return this.http.get<Product[]>(`${API_URL}/products/search`, {
      params: new HttpParams().set('q', query),
    });
  }

  get(id: number): Observable<Product> {
    return this.http.get<Product>(`${API_URL}/products/${id}`);
  }
}
