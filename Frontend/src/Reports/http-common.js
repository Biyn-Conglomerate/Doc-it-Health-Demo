import axios from "axios";
export const  baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}`;
export default axios.create({
  baseURL: baseUrl + "/reports",
  headers: {
    "Content-type": "application/json",
  },
});
