import axios from "axios";
export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/billing`;
// export const baseUrl = `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/billing`;

export default axios.create({
  baseURL: baseUrl,
  headers: {
    "Content-type": "application/json",
  },
});
