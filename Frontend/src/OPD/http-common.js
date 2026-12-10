import axios from "axios";
export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`;
export default axios.create({
  // baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,
  // baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,
  baseURL: baseUrl,
  headers: {
    "Content-type": "application/json",
  },
});
