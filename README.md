# Audio Transcription Pipeline Task for transcription

## Overviewgit
This project implements a simple audio transcription service that converts speech into text using the open-source **Faster-Whisper** speech-to-text model. The service is built using **FastAPI** and exposes a REST API that accepts audio files, converts them into a standard format, transcribes the speech, and returns the transcript with timestamps.

The focus of this project is on engineering design, modularity, and scalability rather than training a speech recognition model from scratch.

---

## Architecture

```
                Audio File
                     |
                     ▼
          FastAPI REST Endpoint
                     |
                     ▼
          Audio Validation
                     |
                     ▼
      FFmpeg Audio Conversion
 (Mono, 16kHz WAV Normalization)
                     |
                     ▼
      Faster-Whisper Transcription
                     |
                     ▼
      Segment Timestamp Generation
                     |
                     ▼
          JSON API Response
```

---

## Project Structure

```
transcription-pipeline/
│
├── app/
│   ├── main.py              # FastAPI application
│   ├── audio_utils.py       # Audio conversion utilities
│   ├── transcriber.py       # Whisper wrapper
│   ├── chunker.py           # Long audio processing
│   └── __init__.py
│
├── uploads/
│
├── requirements.txt
├── run.py
└── README.md
```

---

# Design Decisions

## 1. FastAPI

FastAPI was selected because it provides:

- Automatic REST API generation
- Interactive Swagger documentation
- High performance
- Simple request validation
- Easy deployment

The built-in Swagger UI also makes testing the API straightforward without requiring external tools.

---

## 2. Faster-Whisper

Instead of training a speech recognition model, the project uses the open-source **Faster-Whisper** library.

Reasons:

- Optimized implementation of OpenAI Whisper
- Faster inference
- Lower memory usage
- Supports CPU and GPU
- Provides timestamps automatically

The model is loaded once during application startup and reused across requests to reduce latency.

---

## 3. Audio Normalization

Audio files can come in many formats.

To ensure consistent transcription quality, every uploaded file is converted using FFmpeg into:

- WAV
- Mono channel
- 16 kHz sample rate
- PCM encoding

This normalization removes inconsistencies between different input formats.

---

## 4. Modular Design

The application separates responsibilities into individual modules.

- **main.py**
  - API endpoints

- **audio_utils.py**
  - Audio conversion

- **transcriber.py**
  - Whisper inference

- **chunker.py**
  - Long audio processing

This separation improves readability, maintainability, and testing.

---

## 5. Timestamp Support

The transcription returns timestamps for every speech segment.

Example:

```json
{
    "start": 0.0,
    "end": 2.5,
    "text": "Hello everyone."
}
```

These timestamps are useful for:

- Subtitle generation
- Video indexing
- Audio search
- Downstream NLP tasks

---

## 6. Handling Multiple Audio Formats

Supported formats include:

- WAV
- MP3
- FLAC
- M4A
- OGG

All formats are normalized through FFmpeg before transcription.

---

## 7. Long Audio Processing

Long recordings are processed by:

1. Splitting audio into 60-second chunks
2. Transcribing each chunk independently
3. Adjusting timestamps using chunk offsets
4. Merging all transcript segments

Benefits:

- Lower memory consumption
- Better scalability
- Reduced request timeout risk

---

## 8. Scalability

For production deployment the service can be extended by:

- Background workers (Celery/RQ)
- Redis message queues
- Multiple FastAPI instances
- Docker containers
- Load balancing
- GPU inference

This allows concurrent transcription of multiple audio files.

---

## 9. Error Handling

The service validates:

- File upload
- Supported audio format
- Audio conversion
- Whisper inference

Appropriate HTTP error responses are returned if processing fails.

---

## API Endpoint

### POST /transcribe

Uploads an audio file and returns the transcription.

### Request

Multipart form-data

Parameter:

| Name | Type |
|------|------|
| file | Audio File |

Supported formats:

- WAV
- MP3
- FLAC
- M4A
- OGG

---

## Example Response

```json
{
    "language": "en",
    "text": "Hello everyone. Welcome to today's meeting.",
    "segments": [
        {
            "start": 0.0,
            "end": 2.6,
            "text": "Hello everyone."
        },
        {
            "start": 2.6,
            "end": 5.9,
            "text": "Welcome to today's meeting."
        }
    ]
}
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Install FFmpeg and add it to the system PATH.

---

## Running the Application

Start the server:

```bash
python run.py
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

## Future Improvements

Possible enhancements include:

- Speaker diarization
- Voice activity detection
- Automatic punctuation correction
- Batch transcription
- Real-time streaming transcription
- JWT authentication
- Cloud storage integration (AWS S3 / Azure Blob)
- PostgreSQL for transcript metadata
- Celery with Redis for asynchronous job processing
- Docker and Kubernetes deployment

---

## Technologies Used

- Python 3
- FastAPI
- Faster-Whisper
- FFmpeg
- Pydub
- Uvicorn

---

## Conclusion

This solution demonstrates a modular and scalable speech-to-text pipeline using open-source technologies. The architecture separates API handling, audio preprocessing, transcription, and long-audio processing into independent components, making the project easier to maintain and extend. The design can be enhanced with asynchronous workers, cloud storage, and distributed processing to support production-scale workloads.