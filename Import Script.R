
#!/usr/bin/env Rscript


library(httr)

token <- ""
url <- ""

file_path <- "C:/Users/dagim/Downloads/data_1.csv"
csv_data <- paste(readLines(file_path), collapse = "\n")




formData <- list(
  token = token,
  content = "record",
  action = "import", 
  format = "csv",
  type = "flat",
  overwriteBehavior = "overwrite",   ##normal if you donot want overiting my blank value
  forceAutoNumber = "false",
  data = csv_data,
  dateFormat = "MDY",
  returnContent = "count",
  returnFormat = "json"
)



response <- POST(url, body = formData, encode = "form")

result <- content(response)

print(result) 









