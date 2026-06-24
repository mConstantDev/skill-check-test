const fs = require("fs");

function readLogFile(filePath) {
  return fs.readFileSync(filePath, "utf8");
}

function summarizeLog(content) {
  const lines = content.split("\n").filter(Boolean);

  const summary = {
    totalLines: lines.length,
    errors: 0,
    warnings: 0,
    info: 0,
    http5xx: 0,
  };

  for (const line of lines) {
    if (line.includes("ERROR")) summary.errors += 1;
    if (line.includes("WARN")) summary.warnings += 1;
    if (line.includes("INFO")) summary.info += 1;
    if (/\s5\d{2}\s/.test(line)) summary.http5xx += 1;
  }

  return summary;
}

function printSummary(summary) {
  console.log("Log Summary");
  console.log("-----------");
  console.log(`Total lines: ${summary.totalLines}`);
  console.log(`Errors: ${summary.errors}`);
  console.log(`Warnings: ${summary.warnings}`);
  console.log(`Info: ${summary.info}`);
  console.log(`HTTP 5xx: ${summary.http5xx}`);
}

const content = readLogFile("../examples/application.log");
const summary = summarizeLog(content);

printSummary(summary);