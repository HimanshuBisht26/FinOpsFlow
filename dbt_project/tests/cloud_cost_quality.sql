-- Daily cost validation
select
    Provider,
    BillingCurrency,
    total_billed_cost,
    total_effective_cost,
    total_records
from {{ ref('fct_daily_cloud_cost') }}
where
    total_billed_cost is null
    or total_effective_cost is null
    or total_billed_cost < 0
    or total_effective_cost < 0
    or Provider is null
    or BillingCurrency is null

union all

-- Service-level cost validation
select
    Provider,
    BillingCurrency,
    total_billed_cost,
    total_effective_cost,
    total_records
from {{ ref('fct_service_cloud_cost') }}
where
    total_billed_cost is null
    or total_effective_cost is null
    or total_billed_cost < 0
    or total_effective_cost < 0
    or Provider is null
    or BillingCurrency is null

union all

-- Account-level cost validation
select
    Provider,
    BillingCurrency,
    total_billed_cost,
    total_effective_cost,
    total_records
from {{ ref('fct_account_cloud_cost') }}
where
    total_billed_cost is null
    or total_effective_cost is null
    or total_billed_cost < 0
    or total_effective_cost < 0
    or Provider is null
    or BillingCurrency is null