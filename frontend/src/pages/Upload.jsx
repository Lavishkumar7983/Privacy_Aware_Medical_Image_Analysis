import { useState } from "react";

import Navbar from "../components/Navbar";
import api from "../services/api";

function Upload() {

  const [patientName, setPatientName] =
    useState("");

  const [patientAge, setPatientAge] =
    useState("");

  const [image, setImage] =
    useState(null);

  const [result, setResult] =
    useState(null);

  const [loading, setLoading] =
    useState(false);

  const handlePredict =
    async () => {

    if (!image) {

      alert(
        "Please select image"
      );

      return;
    }

    try {

      setLoading(true);

      const formData =
        new FormData();

      formData.append(
        "image",
        image
      );

      const uploadResponse =
        await api.post(
          "/upload",
          formData,
          {
            headers: {
              "Content-Type":
              "multipart/form-data"
            }
          }
        );

      const filepath =
        uploadResponse.data.filepath;

      const predictResponse =
        await api.post(
          "/predict",
          {
            filepath,
            patient_name:
              patientName,
            patient_age:
              patientAge
          }
        );

      setResult(
        predictResponse.data
      );

    } catch (error) {

      console.log(error);

      alert(
        "Prediction Failed"
      );

    } finally {

      setLoading(false);
    }
  };

  return (

    <div>

      <Navbar />

      <div
        style={{
          padding:"20px"
        }}
      >

        <h1>
          Medical Image Analysis
        </h1>

        <div
          style={{
            marginTop:"20px"
          }}
        >

          <input
            type="text"
            placeholder="Patient Name"
            value={patientName}
            onChange={(e)=>
              setPatientName(
                e.target.value
              )
            }
            style={{
              width:"300px",
              padding:"10px",
              marginBottom:"10px"
            }}
          />

          <br/>

          <input
            type="number"
            placeholder="Patient Age"
            value={patientAge}
            onChange={(e)=>
              setPatientAge(
                e.target.value
              )
            }
            style={{
              width:"300px",
              padding:"10px",
              marginBottom:"10px"
            }}
          />

          <br/>

          <input
            type="file"
            accept="image/*"
            onChange={(e)=>
              setImage(
                e.target.files[0]
              )
            }
          />

          <br/><br/>

          <button
            onClick={
              handlePredict
            }
          >

            {
              loading
              ?
              "Processing..."
              :
              "Upload & Predict"
            }

          </button>

        </div>

        {
          result && (

            <div
              style={{
                marginTop:"40px"
              }}
            >

              <h2>
                Prediction Result
              </h2>

              <p>

                <strong>
                  Disease:
                </strong>

                {" "}

                {
                  result.disease
                }

              </p>

              <p>

                <strong>
                  Confidence:
                </strong>

                {" "}

                {
                  result.confidence
                }%

              </p>

              <h3>
                Heatmap
              </h3>

              <img
                src={
                  "http://localhost:5000/" +
                  result.heatmap_path
                }
                alt="heatmap"
                width="400"
              />

              <br/><br/>

              <a
                href={
                  "http://localhost:5000/api/report/download/" +
                  result.pdf_path
                    .split("/")
                    .pop()
                }
                target="_blank"
                rel="noreferrer"
              >

                Download PDF Report

              </a>

            </div>
          )
        }

      </div>

    </div>
  );
}

export default Upload;