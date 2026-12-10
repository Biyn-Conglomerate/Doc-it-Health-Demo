import axios from "axios";

export default axios.create({
  baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/masters`,
  headers: {
    "Content-type": "application/json",
  },
});
