import axios from "axios";

export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`;
//export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`;
export default axios.create({
  baseURL: baseUrl,
  headers: {
    "Content-type": "application/json",
  },
});

export const serviceListPost = axios.create({
  baseURL: baseUrl,
  headers: {
    "content-type": "multipart/form-data",
  },
});

export const limsApiClient = axios.create({
  //baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/lims`,
  baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/lims`,
  headers: {
    "Content-type": "application/json",
  },
});
