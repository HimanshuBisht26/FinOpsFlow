select
    Provider,
    BillingAccountId,
    BillingCurrency,
    sum(BilledCost) as total_billed_cost,
    sum(EffectiveCost) as total_effective_cost,
    count(*) as total_records

from {{ ref('stg_cloud_billing') }}

group by
    Provider,
    BillingAccountId,
    BillingCurrency