---
id: hur-2024-prometheus-alert-identity
status: draft
archive_year: 2024
category: Observability
labels:
- Observability
- Prometheus
- AI
description: Move a changing score out of alert labels and verify that Prometheus can track the same alert through its waiting period.
---

# Why a Prometheus alert stays pending even when the AI score stays high

The anomaly score has been above 0.9 for twelve minutes. The alert rule says `for: 5m`. Nobody has received a notification, and the Prometheus console shows an alert that became pending a few seconds ago.

Look at the labels before changing the threshold. A decimal score copied into a label can create a new alert identity at every evaluation.

## Keep the identity small

Imagine one series for a fictional checkout service. Its score moves from 0.92 to 0.94 to 0.93 at one-minute intervals. If the rule adds a `score` label containing the current value, Prometheus sees a different label set each time. No single identity has stayed active for five minutes.

This illustrative rule keeps the changing value in an annotation. It assumes the incoming metric itself has stable labels.

```yaml
groups:
  - name: model-review
    rules:
      - alert: CheckoutAnomaly
        expr: checkout_anomaly_score > 0.9
        for: 5m
        labels:
          severity: review
        annotations:
          summary: 'Checkout anomaly score {{ $value }}'
```

Preserve labels that identify the affected service or location. If a model exporter adds a fresh request ID to each sample, changing the rule's annotations alone won't stabilise the series.

## Watch a full five minutes

In a lab, feed the same series six evaluations one minute apart, beginning at minute zero. Keep every score above the threshold. At minute five the alert should be firing. Try a second sequence with 0.89 at minute four. The condition clears and the wait starts again at the next qualifying sample.

Inspect the Prometheus rule state separately from notification delivery. If the rule is firing, follow grouping, routing and silences in Alertmanager. If it keeps resetting, examine missing samples and the full label set.

A model score can justify a review. Include an independent service signal in the response instructions so the engineer knows what to check before acting.

[Prometheus 2.55 alerting rules](https://prometheus.io/docs/prometheus/2.55/configuration/alerting_rules/) · [Template examples](https://prometheus.io/docs/prometheus/2.55/configuration/template_examples/)
