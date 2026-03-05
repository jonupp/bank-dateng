{{ config(materialized='view') }}

select
    customer_id,
    count(*) as total_accounts
from {{ ref('accounts') }}
group by customer_id