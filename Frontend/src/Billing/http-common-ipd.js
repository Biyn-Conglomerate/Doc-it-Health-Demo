import axios from "axios";

export const baseUrl2 = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/ipd`;
// export const baseUrl2 = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/ipd`;

export const ipdApi = axios.create({
  baseURL: baseUrl2,
  headers: {
    "Content-type": "application/json",
  },
});
