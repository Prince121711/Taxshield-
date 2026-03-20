const API = "http://127.0.0.1:8000"
const user_id = 1
async function addIncome(){

let amount = document.getElementById("incomeAmount").value
let source = document.getElementById("incomeSource").value

await fetch(API+"/income",{

method:"POST",
headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

user_id:user_id,
amount:parseFloat(amount),
source:source,
date:"2026-03-16"

})

})

alert("Income Added")

}
function getGST(){

let outputGST = parseFloat(document.getElementById("outputGST").value) || 0

let inputGST = parseFloat(document.getElementById("inputGST").value) || 0

let gstPayable = outputGST - inputGST

document.getElementById("gstResult").innerHTML =

"GST Payable: ₹" + gstPayable

}
async function addExpense(){

let item = document.getElementById("expenseItem").value
let amount = document.getElementById("expenseAmount").value

await fetch(API+"/expense",{

method:"POST",
headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

user_id:user_id,
item:item,
amount:parseFloat(amount),
date:"2026-03-16"

})

})

alert("Expense Added")

}
async function uploadStatement(){

let file = document.getElementById("bankFile").files[0]

let formData = new FormData()

formData.append("file", file)

let res = await fetch(API + "/upload-bank-statement?user_id=" + user_id,{

method: "POST",
body: formData

})

let data = await res.json()

document.getElementById("bankResult").innerHTML =
"Detected incomes: " + data.income_detected

}
async function scanBill(){

let file = document.getElementById("billFile").files[0]

let formData = new FormData()
formData.append("file", file)

let res = await fetch(API + "/scan-bill?user_id=" + user_id,{
method: "POST",
body: formData
})

let data = await res.json()

let result = data.ocr_result

document.getElementById("ocrResult").innerHTML =

"Amount: ₹" + result.amount + "<br>" +
"Vendor: " + result.vendor + "<br>" +
"Date: " + result.date + "<br>" +
"OCR Confidence: " + result.ocr_confidence + "%<br>" +
"Accuracy Score: " + result.accuracy_score + "%"

alert("Bill scanned. Amount: "+data.ocr_result.amount)
if(result.accuracy_score < 60){
    alert("⚠ Low OCR accuracy. Please retake image")
}
}



async function uploadVoice(){

let file = document.getElementById("voiceFile").files[0]

let formData = new FormData()

formData.append("file",file)

let res = await fetch(API+"/voice-expense?user_id="+user_id,{

method:"POST",
body:formData

})

let data = await res.json()

alert("Voice expense added: "+data.voice_result.amount)

}
async function getProfit(){

let res = await fetch(API+"/profit-summary?user_id="+user_id)

let data = await res.json()

document.getElementById("profitResult").innerHTML =

"Income: "+data.total_income+
"<br>Expense: "+data.total_expense+
"<br>Profit: "+data.profit

}
async function generateReport(){

let res = await fetch(API+"/generate-report?user_id="+user_id)

let data = await res.json()

document.getElementById("reportResult").innerHTML =

"Report generated: "+data.file

}
function downloadReport(){

let url = API + "/download-report?user_id=" + user_id

window.open(url)

}
async function loadDashboard(){

let res = await fetch(API + "/dashboard?user_id=" + user_id)

let data = await res.json()

document.getElementById("dashboard").innerHTML =

"Income: ₹" + data.total_income +
"<br>Expense: ₹" + data.total_expense +
"<br>Profit: ₹" + data.profit +
"<br>Tax: ₹" + data.tax

}
async function loadChart(){

let res = await fetch(API + "/dashboard?user_id=" + user_id)

let data = await res.json()

let ctx = document.getElementById("financeChart").getContext("2d")

new Chart(ctx, {
    type: "bar",
    data: {
        labels: ["Income", "Expense", "Profit"],
        datasets: [{
            label: "Financial Data",
            data: [data.total_income, data.total_expense, data.profit]
        }]
    }
})

}