import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from backend.config.settings import settings
from backend.utils.helpers import setup_logger
from backend.models.schemas import FileResult

logger = setup_logger(__name__)

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

class GoogleDriveService:
    def __init__(self):
        self.service = None
        self.is_mocked = False
        self._initialize_service()

    def _initialize_service(self):
        creds_path = settings.google_application_credentials
        if creds_path and os.path.exists(creds_path):
            try:
                creds = service_account.Credentials.from_service_account_file(
                    creds_path, scopes=SCOPES)
                self.service = build('drive', 'v3', credentials=creds)
                logger.info("Successfully initialized Google Drive service.")
            except Exception as e:
                logger.error(f"Failed to initialize Drive service: {e}. Using mock mode.")
                self.is_mocked = True
        else:
            logger.warning("No credentials.json found. Using MOCK mode for Google Drive API.")
            self.is_mocked = True

    def search_files(self, q_query: str, page_size: int = 10):
        if self.is_mocked:
            return self._mock_search(q_query)
        
        try:
            logger.info(f"Executing Drive Search with query: {q_query}")
            
            # Add shared folder restriction if provided
            if settings.drive_shared_folder_id:
                folder_q = f"'{settings.drive_shared_folder_id}' in parents"
                if q_query:
                    q_query = f"({q_query}) and {folder_q}"
                else:
                    q_query = folder_q

            results = self.service.files().list(
                q=q_query,
                pageSize=page_size,
                fields="nextPageToken, files(id, name, mimeType, webViewLink, iconLink, thumbnailLink, modifiedTime, size)",
                spaces='drive'
            ).execute()
            
            items = results.get('files', [])
            return [FileResult(**item) for item in items]
        except Exception as e:
            logger.error(f"Error during Drive API call: {e}")
            raise

    def _mock_search(self, q_query: str):
        """Graceful fallback returning dummy responses when no credentials exist."""
        logger.info(f"Mock Drive Search called with query: {q_query}")
        
        dummy_data = [
            FileResult(
                id="1a2b3c",
                name="Q3 Financial Report.pdf",
                mimeType="application/pdf",
                webViewLink="https://drive.google.com/file/d/1a2b3c/view",
                iconLink="https://upload.wikimedia.org/wikipedia/commons/8/87/PDF_file_icon.svg",
                modifiedTime="2023-10-01T10:00:00.000Z",
                size="1048576"
            ),
            FileResult(
                id="4d5e6f",
                name="Project Alpha Invoice.docx",
                mimeType="application/vnd.google-apps.document",
                webViewLink="https://docs.google.com/document/d/4d5e6f/edit",
                iconLink="https://upload.wikimedia.org/wikipedia/commons/0/01/Google_Docs_logo_%282014-2020%29.svg",
                modifiedTime="2023-10-05T14:30:00.000Z",
                size="512000"
            ),
            FileResult(
                id="7g8h9i",
                name="Employee Roster.xlsx",
                mimeType="application/vnd.google-apps.spreadsheet",
                webViewLink="https://docs.google.com/spreadsheets/d/7g8h9i/edit",
                iconLink="https://upload.wikimedia.org/wikipedia/commons/3/30/Google_Sheets_logo_%282014-2020%29.svg",
                modifiedTime="2023-10-10T09:15:00.000Z",
                size="204800"
            )
        ]
        
        # Simple mock filtering based on query string presence
        if "pdf" in q_query.lower():
            return [dummy_data[0]]
        elif "invoice" in q_query.lower() or "document" in q_query.lower():
            return [dummy_data[1]]
        elif "spreadsheet" in q_query.lower() or "roster" in q_query.lower():
            return [dummy_data[2]]
            
        return dummy_data

drive_service = GoogleDriveService()
