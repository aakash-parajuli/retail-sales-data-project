<CodeBlock language="markdown" editable>
# Data Source Documentation
1. Dataset Name
Online Retail Dataset
2. Source
UCI Machine Learning Repository
3. Dataset Description
The dataset contains historical transactions from a UK-based online retail company.

The company mainly sells gift products, and its customers include wholesalers.
4. Dataset Information
- Records: 541,909
- File format: Excel (.xlsx)
- File name: Online Retail.xlsx
- Time period: 01 December 2010 to 09 December 2011
- Currency: GBP (£)
- Licence: CC BY 4.0
5. Column Information
Column	Description
InvoiceNo	Transaction invoice number
StockCode	Product identifier
Description	Product description
Quantity	Number of products
InvoiceDate	Transaction date and time
UnitPrice	Price per unit
CustomerID	Customer identifier
Country	Customer's country

6. Known Data Considerations
- Invoice numbers beginning with C indicate cancellations.
- Some customer IDs may be missing.
- Some product descriptions may be missing.
- Negative quantities may occur.
- Duplicate transaction lines need investigation.
7. Data Handling Policy
- Original data must remain unchanged.
- Cleaned data will be saved separately.
- Invalid records will be documented.
- Data transformations will be reproducible.
8. Dataset Attribution
Chen, D. (2015). Online Retail.
UCI Machine Learning Repository.

</CodeBlock>