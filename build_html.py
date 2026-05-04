import os

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ERP Portal - {title}</title>
    <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
</head>
<body>
    <div class="container mt-5">
        <h1 class="mb-4">ERP Portal - {title}</h1>
        <p>
            <a href="index.html">Finance</a> | 
            <a href="sales.html">Sales</a> | 
            <a href="crm.html">CRM</a> | 
            <a href="production.html">Production</a> | 
            <a href="supply_chain.html">Supply Chain</a>
        </p>
        <div class="row">
{cards}
        </div>
    </div>

    <!-- Add your scripts at the end of the body -->
    <script src="https://code.jquery.com/jquery-3.5.1.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/PapaParse/5.3.0/papaparse.min.js"></script>
    <script>
{script}
    </script>
</body>
</html>"""

card_template = """            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-body">
                        <h5 class="card-title">{chart_title}</h5>
                        <canvas id="{chart_id}"></canvas> 
                    </div>
                </div>
            </div>"""

pages = {
    "index.html": {
        "title": "Finance",
        "charts": [
            ("Revenue vs Expenses", "revExpChart"),
            ("Profit Trend", "profitChart"),
            ("Budget Allocation", "budgetChart"),
            ("Cash Flow", "cashFlowChart"),
            ("AR Aging", "arChart")
        ],
        "script": """
        var ctx1 = document.getElementById('revExpChart').getContext('2d');
        var revExpChart = new Chart(ctx1, { type: 'bar', data: { labels: [], datasets: [{label: 'Revenue', data: [], backgroundColor: 'rgba(75, 192, 192, 0.2)', borderColor: 'rgba(75, 192, 192, 1)', borderWidth: 1}, {label: 'Expenses', data: [], backgroundColor: 'rgba(255, 99, 132, 0.2)', borderColor: 'rgba(255, 99, 132, 1)', borderWidth: 1}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx2 = document.getElementById('profitChart').getContext('2d');
        var profitChart = new Chart(ctx2, { type: 'line', data: { labels: [], datasets: [{label: 'Profit', data: [], borderColor: 'rgba(54, 162, 235, 1)', borderWidth: 2, fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx3 = document.getElementById('budgetChart').getContext('2d');
        var budgetChart = new Chart(ctx3, { type: 'pie', data: { labels: ['Marketing', 'R&D', 'Ops', 'HR'], datasets: [{data: [], backgroundColor: ['#ff6384', '#36a2eb', '#cc65fe', '#ffce56']}] } });

        var ctx4 = document.getElementById('cashFlowChart').getContext('2d');
        var cashFlowChart = new Chart(ctx4, { type: 'radar', data: { labels: [], datasets: [{label: 'Cash In', data: [], backgroundColor: 'rgba(153, 102, 255, 0.2)', borderColor: 'rgba(153, 102, 255, 1)'}, {label: 'Cash Out', data: [], backgroundColor: 'rgba(255, 159, 64, 0.2)', borderColor: 'rgba(255, 159, 64, 1)'}] }, options: { elements: { line: { borderWidth: 3 } } } });

        var ctx5 = document.getElementById('arChart').getContext('2d');
        var arChart = new Chart(ctx5, { type: 'doughnut', data: { labels: ['0-30 Days', '31-60 Days', '61-90 Days', '90+ Days'], datasets: [{data: [], backgroundColor: ['#4bc0c0', '#36a2eb', '#ffcd56', '#ff9f40']}] } });

        function fetchDataAndUpdateChart() {
            Papa.parse('data/finance.csv', {
                download: true,
                header: true,
                complete: function(results) {
                    var data = results.data.filter(row => row.Month);
                    var labels = data.map(row => row.Month);
                    
                    revExpChart.data.labels = labels;
                    revExpChart.data.datasets[0].data = data.map(row => row.Revenue);
                    revExpChart.data.datasets[1].data = data.map(row => row.Expenses);
                    revExpChart.update();

                    profitChart.data.labels = labels;
                    profitChart.data.datasets[0].data = data.map(row => row.Profit);
                    profitChart.update();

                    var lastRow = data[data.length - 1];
                    budgetChart.data.datasets[0].data = [lastRow.Budget_Marketing, lastRow.Budget_R_and_D, lastRow.Budget_Ops, lastRow.Budget_HR];
                    budgetChart.update();

                    cashFlowChart.data.labels = labels;
                    cashFlowChart.data.datasets[0].data = data.map(row => row.Cash_Flow_In);
                    cashFlowChart.data.datasets[1].data = data.map(row => row.Cash_Flow_Out);
                    cashFlowChart.update();

                    arChart.data.datasets[0].data = [lastRow.AR_0_30, lastRow.AR_31_60, lastRow.AR_61_90, lastRow.AR_90_plus];
                    arChart.update();
                },
                error: function(error) { console.error('Error fetching data:', error); }
            });
        }
        fetchDataAndUpdateChart();
        """
    },
    "sales.html": {
        "title": "Sales",
        "charts": [
            ("Sales vs Target", "salesTargetChart"),
            ("Sales by Region", "regionChart"),
            ("Sales by Category", "categoryChart"),
            ("Monthly Growth", "growthChart"),
            ("Top Products Trend", "topProductsChart")
        ],
        "script": """
        var ctx1 = document.getElementById('salesTargetChart').getContext('2d');
        var salesTargetChart = new Chart(ctx1, { type: 'bar', data: { labels: [], datasets: [{label: 'Sales', data: [], backgroundColor: 'rgba(75, 192, 192, 0.2)', borderColor: 'rgba(75, 192, 192, 1)', borderWidth: 1}, {label: 'Target', data: [], type: 'line', borderColor: 'rgba(255, 99, 132, 1)', fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx2 = document.getElementById('regionChart').getContext('2d');
        var regionChart = new Chart(ctx2, { type: 'pie', data: { labels: ['North', 'South', 'East', 'West'], datasets: [{data: [], backgroundColor: ['#ff6384', '#36a2eb', '#cc65fe', '#ffce56']}] } });

        var ctx3 = document.getElementById('categoryChart').getContext('2d');
        var categoryChart = new Chart(ctx3, { type: 'doughnut', data: { labels: ['Electronics', 'Clothing', 'Home', 'Toys', 'Sports'], datasets: [{data: [], backgroundColor: ['#4bc0c0', '#36a2eb', '#ffcd56', '#ff9f40', '#9966ff']}] } });

        var ctx4 = document.getElementById('growthChart').getContext('2d');
        var growthChart = new Chart(ctx4, { type: 'line', data: { labels: [], datasets: [{label: 'Sales Trend', data: [], borderColor: 'rgba(54, 162, 235, 1)', borderWidth: 2, fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx5 = document.getElementById('topProductsChart').getContext('2d');
        var topProductsChart = new Chart(ctx5, { type: 'radar', data: { labels: ['Electronics', 'Clothing', 'Home', 'Toys', 'Sports'], datasets: [{label: 'Latest Month Categories', data: [], backgroundColor: 'rgba(153, 102, 255, 0.2)', borderColor: 'rgba(153, 102, 255, 1)'}] }, options: { elements: { line: { borderWidth: 3 } } } });

        function fetchDataAndUpdateChart() {
            Papa.parse('data/sales.csv', {
                download: true,
                header: true,
                complete: function(results) {
                    var data = results.data.filter(row => row.Month);
                    var labels = data.map(row => row.Month);
                    
                    salesTargetChart.data.labels = labels;
                    salesTargetChart.data.datasets[0].data = data.map(row => row.Sales);
                    salesTargetChart.data.datasets[1].data = data.map(row => row.Target);
                    salesTargetChart.update();

                    var lastRow = data[data.length - 1];
                    regionChart.data.datasets[0].data = [lastRow.Region_North, lastRow.Region_South, lastRow.Region_East, lastRow.Region_West];
                    regionChart.update();

                    categoryChart.data.datasets[0].data = [lastRow.Cat_Electronics, lastRow.Cat_Clothing, lastRow.Cat_Home, lastRow.Cat_Toys, lastRow.Cat_Sports];
                    categoryChart.update();

                    growthChart.data.labels = labels;
                    growthChart.data.datasets[0].data = data.map(row => row.Sales);
                    growthChart.update();

                    topProductsChart.data.datasets[0].data = [lastRow.Cat_Electronics, lastRow.Cat_Clothing, lastRow.Cat_Home, lastRow.Cat_Toys, lastRow.Cat_Sports];
                    topProductsChart.update();
                },
                error: function(error) { console.error('Error fetching data:', error); }
            });
        }
        fetchDataAndUpdateChart();
        """
    },
    "crm.html": {
        "title": "CRM",
        "charts": [
            ("Customer Acquisition Cost", "cacChart"),
            ("Customer Satisfaction (CSAT)", "csatChart"),
            ("Demographics", "demoChart"),
            ("Churn Rate", "churnChart"),
            ("Support Tickets", "ticketChart")
        ],
        "script": """
        var ctx1 = document.getElementById('cacChart').getContext('2d');
        var cacChart = new Chart(ctx1, { type: 'bar', data: { labels: [], datasets: [{label: 'CAC', data: [], backgroundColor: 'rgba(75, 192, 192, 0.2)', borderColor: 'rgba(75, 192, 192, 1)', borderWidth: 1}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx2 = document.getElementById('csatChart').getContext('2d');
        var csatChart = new Chart(ctx2, { type: 'line', data: { labels: [], datasets: [{label: 'CSAT', data: [], borderColor: 'rgba(54, 162, 235, 1)', borderWidth: 2, fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx3 = document.getElementById('demoChart').getContext('2d');
        var demoChart = new Chart(ctx3, { type: 'polarArea', data: { labels: ['18-24', '25-34', '35-44', '45+'], datasets: [{data: [], backgroundColor: ['rgba(255, 99, 132, 0.5)', 'rgba(54, 162, 235, 0.5)', 'rgba(255, 206, 86, 0.5)', 'rgba(75, 192, 192, 0.5)']}] } });

        var ctx4 = document.getElementById('churnChart').getContext('2d');
        var churnChart = new Chart(ctx4, { type: 'radar', data: { labels: [], datasets: [{label: 'Churn Rate %', data: [], backgroundColor: 'rgba(255, 99, 132, 0.2)', borderColor: 'rgba(255, 99, 132, 1)', borderWidth: 2}] }, options: { elements: { line: { borderWidth: 3 } } } });

        var ctx5 = document.getElementById('ticketChart').getContext('2d');
        var ticketChart = new Chart(ctx5, { type: 'doughnut', data: { labels: ['Billing', 'Technical', 'General'], datasets: [{data: [], backgroundColor: ['#4bc0c0', '#36a2eb', '#ffcd56']}] } });

        function fetchDataAndUpdateChart() {
            Papa.parse('data/crm.csv', {
                download: true,
                header: true,
                complete: function(results) {
                    var data = results.data.filter(row => row.Month);
                    var labels = data.map(row => row.Month);
                    
                    cacChart.data.labels = labels;
                    cacChart.data.datasets[0].data = data.map(row => row.CAC);
                    cacChart.update();

                    csatChart.data.labels = labels;
                    csatChart.data.datasets[0].data = data.map(row => row.CSAT);
                    csatChart.update();

                    var lastRow = data[data.length - 1];
                    demoChart.data.datasets[0].data = [lastRow.Demo_18_24, lastRow.Demo_25_34, lastRow.Demo_35_44, lastRow.Demo_45_plus];
                    demoChart.update();

                    churnChart.data.labels = labels;
                    churnChart.data.datasets[0].data = data.map(row => row.Churn_Rate);
                    churnChart.update();

                    ticketChart.data.datasets[0].data = [lastRow.Ticket_Billing, lastRow.Ticket_Technical, lastRow.Ticket_General];
                    ticketChart.update();
                },
                error: function(error) { console.error('Error fetching data:', error); }
            });
        }
        fetchDataAndUpdateChart();
        """
    },
    "production.html": {
        "title": "Production",
        "charts": [
            ("Output vs Capacity", "outputChart"),
            ("Defect Rate", "defectChart"),
            ("Downtime Breakdown", "downtimeChart"),
            ("Production Costs", "costChart"),
            ("Inventory Levels", "invChart")
        ],
        "script": """
        var ctx1 = document.getElementById('outputChart').getContext('2d');
        var outputChart = new Chart(ctx1, { type: 'bar', data: { labels: [], datasets: [{label: 'Output', data: [], backgroundColor: 'rgba(75, 192, 192, 0.2)', borderColor: 'rgba(75, 192, 192, 1)', borderWidth: 1}, {label: 'Capacity', data: [], type: 'line', borderColor: 'rgba(255, 99, 132, 1)', fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx2 = document.getElementById('defectChart').getContext('2d');
        var defectChart = new Chart(ctx2, { type: 'line', data: { labels: [], datasets: [{label: 'Defect Rate %', data: [], borderColor: 'rgba(54, 162, 235, 1)', borderWidth: 2, fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx3 = document.getElementById('downtimeChart').getContext('2d');
        var downtimeChart = new Chart(ctx3, { type: 'polarArea', data: { labels: ['Maintenance', 'Breakdown', 'Setup'], datasets: [{data: [], backgroundColor: ['rgba(255, 99, 132, 0.5)', 'rgba(54, 162, 235, 0.5)', 'rgba(204, 101, 254, 0.5)']}] } });

        var ctx4 = document.getElementById('costChart').getContext('2d');
        var costChart = new Chart(ctx4, { type: 'radar', data: { labels: [], datasets: [{label: 'Labor', data: [], backgroundColor: 'rgba(75, 192, 192, 0.2)', borderColor: 'rgba(75, 192, 192, 1)'}, {label: 'Materials', data: [], backgroundColor: 'rgba(255, 99, 132, 0.2)', borderColor: 'rgba(255, 99, 132, 1)'}] }, options: { elements: { line: { borderWidth: 3 } } } });

        var ctx5 = document.getElementById('invChart').getContext('2d');
        var invChart = new Chart(ctx5, { type: 'doughnut', data: { labels: ['Raw', 'WIP', 'Finished'], datasets: [{data: [], backgroundColor: ['#4bc0c0', '#36a2eb', '#ffcd56']}] } });

        function fetchDataAndUpdateChart() {
            Papa.parse('data/production.csv', {
                download: true,
                header: true,
                complete: function(results) {
                    var data = results.data.filter(row => row.Month);
                    var labels = data.map(row => row.Month);
                    
                    outputChart.data.labels = labels;
                    outputChart.data.datasets[0].data = data.map(row => row.Output);
                    outputChart.data.datasets[1].data = data.map(row => row.Capacity);
                    outputChart.update();

                    defectChart.data.labels = labels;
                    defectChart.data.datasets[0].data = data.map(row => row.Defect_Rate);
                    defectChart.update();

                    var lastRow = data[data.length - 1];
                    downtimeChart.data.datasets[0].data = [lastRow.Downtime_Maintenance, lastRow.Downtime_Breakdown, lastRow.Downtime_Setup];
                    downtimeChart.update();

                    costChart.data.labels = labels;
                    costChart.data.datasets[0].data = data.map(row => row.Cost_Labor);
                    costChart.data.datasets[1].data = data.map(row => row.Cost_Materials);
                    costChart.update();

                    invChart.data.datasets[0].data = [lastRow.Inv_Raw, lastRow.Inv_WIP, lastRow.Inv_Finished];
                    invChart.update();
                },
                error: function(error) { console.error('Error fetching data:', error); }
            });
        }
        fetchDataAndUpdateChart();
        """
    },
    "supply_chain.html": {
        "title": "Supply Chain",
        "charts": [
            ("On-Time Delivery", "deliveryChart"),
            ("Supplier Scores", "supplierChart"),
            ("Freight Costs", "freightChart"),
            ("Inventory Turnover", "turnoverChart"),
            ("Lead Times", "leadTimeChart")
        ],
        "script": """
        var ctx1 = document.getElementById('deliveryChart').getContext('2d');
        var deliveryChart = new Chart(ctx1, { type: 'line', data: { labels: [], datasets: [{label: 'On-Time Delivery %', data: [], borderColor: 'rgba(75, 192, 192, 1)', borderWidth: 2, fill: false}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx2 = document.getElementById('supplierChart').getContext('2d');
        var supplierChart = new Chart(ctx2, { type: 'bar', data: { labels: [], datasets: [{label: 'Supplier A', data: [], backgroundColor: 'rgba(255, 99, 132, 0.2)'}, {label: 'Supplier B', data: [], backgroundColor: 'rgba(54, 162, 235, 0.2)'}] }, options: { scales: { y: { beginAtZero: true } } } });

        var ctx3 = document.getElementById('freightChart').getContext('2d');
        var freightChart = new Chart(ctx3, { type: 'pie', data: { labels: ['Air', 'Sea', 'Land'], datasets: [{data: [], backgroundColor: ['#ff6384', '#36a2eb', '#cc65fe']}] } });

        var ctx4 = document.getElementById('turnoverChart').getContext('2d');
        var turnoverChart = new Chart(ctx4, { type: 'radar', data: { labels: [], datasets: [{label: 'Inv Turnover Rate', data: [], backgroundColor: 'rgba(153, 102, 255, 0.2)', borderColor: 'rgba(153, 102, 255, 1)', borderWidth: 2}] }, options: { elements: { line: { borderWidth: 3 } } } });

        var ctx5 = document.getElementById('leadTimeChart').getContext('2d');
        var leadTimeChart = new Chart(ctx5, { type: 'polarArea', data: { labels: ['Raw Materials', 'Packaging'], datasets: [{data: [], backgroundColor: ['rgba(75, 192, 192, 0.5)', 'rgba(255, 159, 64, 0.5)']}] } });

        function fetchDataAndUpdateChart() {
            Papa.parse('data/supply_chain.csv', {
                download: true,
                header: true,
                complete: function(results) {
                    var data = results.data.filter(row => row.Month);
                    var labels = data.map(row => row.Month);
                    
                    deliveryChart.data.labels = labels;
                    deliveryChart.data.datasets[0].data = data.map(row => row.On_Time_Delivery);
                    deliveryChart.update();

                    supplierChart.data.labels = labels;
                    supplierChart.data.datasets[0].data = data.map(row => row.Supplier_A_Score);
                    supplierChart.data.datasets[1].data = data.map(row => row.Supplier_B_Score);
                    supplierChart.update();

                    var lastRow = data[data.length - 1];
                    freightChart.data.datasets[0].data = [lastRow.Freight_Air, lastRow.Freight_Sea, lastRow.Freight_Land];
                    freightChart.update();

                    turnoverChart.data.labels = labels;
                    turnoverChart.data.datasets[0].data = data.map(row => row.Inv_Turnover);
                    turnoverChart.update();

                    var lastRow = data[data.length - 1];
                    leadTimeChart.data.datasets[0].data = [lastRow.Lead_Time_Raw, lastRow.Lead_Time_Pack];
                    leadTimeChart.update();
                },
                error: function(error) { console.error('Error fetching data:', error); }
            });
        }
        fetchDataAndUpdateChart();
        """
    }
}

for filename, info in pages.items():
    cards_html = ""
    for chart_title, chart_id in info["charts"]:
        cards_html += card_template.format(chart_title=chart_title, chart_id=chart_id) + "\n"
    
    html_content = template.format(
        title=info["title"],
        cards=cards_html.rstrip(),
        script=info["script"].strip()
    )
    
    with open(f"/Users/arnold/Downloads/project2/{filename}", "w") as f:
        f.write(html_content)

print("Finished generating all HTML files using the exact required template.")
