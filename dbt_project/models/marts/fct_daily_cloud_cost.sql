select
    cast(ChargePeriodStart as date) as usage_date,
    Provider,
    BillingCurrency,
    sum(BilledCost) as total_billed_cost,
    sum(EffectiveCost) as total_effective_cost,
    count(*) as total_records

from {{ ref('stg_cloud_billing') }}

group by
    cast(ChargePeriodStart as date),
    Provider,
    BillingCurrency