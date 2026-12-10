import axios from "axios";

export const mastersApiClient = axios.create({
  baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,
  //baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,
  headers: {
    "Content-type": "application/json",
  },
});

export const limsApiClient = axios.create({
  baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/lims`,
  //baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/lims`,
  headers: {
    "Content-type": "application/json",
  },
});
