import axios from "axios";

export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/reports`;
 const baseUrlReport = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/reports`;
export default axios.create({
  // baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,

  baseURL: baseUrlReport,

  headers: {
    "Content-type": "application/json",
  },
});


export const pdfUrl =  axios.create({
  // baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,

  baseURL: baseUrl,

  headers: {
    "Content-type": "application/json",
  },
});
