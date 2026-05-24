                    🌐 Internet
                          │
                    ┌─────▼─────┐
                    │  Ingress  │
                    └─────┬─────┘
                          │
          ┌───────────────┼────────────────┐
          ▼                                ▼
   Frontend Service                 Backend Service
          │                                │
     Frontend Pods                   Backend Pods
                                              │
                     ┌────────────────────────┘
                     ▼
               ML Fraud Models
                     │
                     ▼
                 Neon Database

          ▲
          │
 Prometheus + Grafana Monitoring
