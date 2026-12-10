import axios from "axios";
export default axios.create({
  baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/api/user-service`,
  headers: {
    "Content-type": "application/json",
  },
});
