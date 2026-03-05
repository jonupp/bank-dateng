{{ config(materialized='view') }}

select
    c.customer_id,
    count(t.transaction_id) as nr_transactions
from {{ ref('customers') }} as c
left join {{ ref('accounts') }} as a
    on c.customer_id = a.customer_id
left join {{ ref('transactions') }} as t
    on a.account_id = t.account_id
group by c.customer_id