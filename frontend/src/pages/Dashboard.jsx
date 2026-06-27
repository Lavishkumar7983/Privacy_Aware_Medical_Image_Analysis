import { useEffect } from "react";
import { useState } from "react";

import Navbar from "../components/Navbar";
import api from "../services/api";

function Dashboard() {

  const [stats, setStats] =
    useState(null);

  useEffect(() => {

    fetchDashboard();

  }, []);

  const fetchDashboard =
    async () => {

    try {

      const response =
        await api.get(
          "/dashboard/stats"
        );

      setStats(
        response.data
      );

    } catch (error) {

      console.log(error);
    }
  };

  if (!stats) {

    return <h2>
      Loading...
    </h2>;
  }

  return (

    <div>

      <Navbar />

      <div
        style={{
          padding:"20px"
        }}
      >

        <h1>
          Dashboard
        </h1>

        <div
          style={{
            display:"flex",
            gap:"20px",
            marginTop:"20px"
          }}
        >

          <div
            style={{
              border:"1px solid gray",
              padding:"20px"
            }}
          >
            <h3>
              Total Reports
            </h3>

            <p>
              {stats.totalReports}
            </p>
          </div>

          <div
            style={{
              border:"1px solid gray",
              padding:"20px"
            }}
          >
            <h3>
              Total Patients
            </h3>

            <p>
              {stats.totalPatients}
            </p>
          </div>

          <div
            style={{
              border:"1px solid gray",
              padding:"20px"
            }}
          >
            <h3>
              Pneumonia Cases
            </h3>

            <p>
              {stats.pneumoniaCases}
            </p>
          </div>

          <div
            style={{
              border:"1px solid gray",
              padding:"20px"
            }}
          >
            <h3>
              Normal Cases
            </h3>

            <p>
              {stats.normalCases}
            </p>
          </div>

        </div>

        <h2
          style={{
            marginTop:"40px"
          }}
        >
          Recent Reports
        </h2>

        <table
          border="1"
          cellPadding="10"
          style={{
            marginTop:"20px"
          }}
        >

          <thead>

            <tr>

              <th>
                Patient
              </th>

              <th>
                Disease
              </th>

              <th>
                Confidence
              </th>

            </tr>

          </thead>

          <tbody>

            {
              stats.recentReports.map(
                (
                  report,
                  index
                ) => (

                  <tr key={index}>

                    <td>
                      {report.patient_name}
                    </td>

                    <td>
                      {report.disease}
                    </td>

                    <td>
                      {report.confidence}%
                    </td>

                  </tr>
                )
              )
            }

          </tbody>

        </table>

      </div>

    </div>
  );
}

export default Dashboard;