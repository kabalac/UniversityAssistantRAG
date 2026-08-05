import os


class SourceService:

    @staticmethod
    def extract_sources(documents):

        sources = []

        for doc in documents:

            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page", 0) + 1

            filename = os.path.basename(source)

            sources.append({
                "document": filename,
                "page": page,
                "url": f"/Assets/{filename}"
            })

        # Remove duplicates
        unique_sources = []

        seen = set()

        for source in sources:

            key = (
                source["document"],
                source["page"]
            )

            if key not in seen:
                seen.add(key)
                unique_sources.append(source)

        return unique_sources