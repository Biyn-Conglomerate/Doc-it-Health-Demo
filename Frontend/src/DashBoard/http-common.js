import axios from "axios";

export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/api/user-service`;
// export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/api/user-service`;

export default axios.create({
  //Base URL For Dashboard Sidebar Menu
  baseURL: baseUrl,
  headers: {
    "Content-type": "application/json",
  },
});
