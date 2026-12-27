select
    Provider,
    BillingAccountId,
    BillingCurrency,
    BillingPeriodStart,
    BillingPeriodEnd,
    ChargePeriodStart,
    ChargePeriodEnd,
    ServiceName,
    ResourceId,
    ConsumedQuantity,
    BilledCost,
    ChargeDescription,
    ChargeCategory,
    EffectiveCost

from read_parquet([
    '../data/processed/aws/focus_aws.parquet',
    '../data/processed/azure/focus_azure.parquet'
])