{{ config(materialized='view') }}

select
    sum(abs(amount)) as sum_abs_last_7_days,
    avg(abs(amount)) as avg_abs_last_7_days,

    count(*) as total_transactions_last_7_days,

    sum(case when transaction_type = 'deposit' then 1 else 0 end) as deposit_count,
    sum(case when transaction_type = 'withdrawal' then 1 else 0 end) as withdrawal_count

from {{ ref('transactions') }}
where transaction_date >= current_date - interval 7 day