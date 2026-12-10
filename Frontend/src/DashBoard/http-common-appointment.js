import axios from "axios";

export default axios.create({

  baseURL: `${process.env.REACT_APP_API_URL || "http://localhost:8090"}/opd`,
  // baseURL: "http://ec2-3-93-66-50.compute-1.amazonaws.com:8090/masters",
  headers: {
    "Content-type": "application/json",
  },
});
