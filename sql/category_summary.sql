SELECT
 Category,
 count(*) AS Order_Count,
 sum(Net_Sales) AS Total_Net_Sales
FROM sales_orders_clean
 Group BY Category
 ORDER BY Total_Net_Sales DESC;
  
  
 