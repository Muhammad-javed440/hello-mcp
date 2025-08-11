from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", stateless_http=True)

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

@mcp.tool(name="get_image", description="Get an image from a URL")
def get_image(url: str):
    """Fetch an image from a given URL."""
    import requests
    from PIL import Image
    from io import BytesIO

    response = requests.get(url)
    if response.status_code == 200:
        image = Image.open(BytesIO(response.content))
        return {"status": "success", "image": image}
    else:
        return {"status": "error", "message": "Failed to fetch image"}
@mcp.tool(name="list_docs", description="List all available documents")
def list_docs():
    """Return a list of all document IDs."""
    return {"docs": list(docs.keys())}
@mcp.tool(name="get_doc", description="Get the contents of a document by ID")
def get_doc(doc_id: str):
    """Return the contents of a document by its ID."""
    if doc_id in docs:
        return {"doc_id": doc_id, "content": docs[doc_id]}
    else:
        return {"error": "Document not found", "doc_id": doc_id}
@mcp.tool(name="rewrite_doc", description="Rewrite a document in markdown format")
def rewrite_doc(doc_id: str):
    """Rewrite a document in markdown format."""
    if doc_id in docs:
        content = docs[doc_id]
        # Simple rewrite to markdown (this is a placeholder, actual implementation may vary)
        markdown_content = f"# {doc_id}\n\n{content}"
        return {"doc_id": doc_id, "markdown_content": markdown_content}
    else:
        return {"error": "Document not found", "doc_id": doc_id}
@mcp.tool(name="summarize_doc", description="Summarize a document")
def summarize_doc(doc_id: str):
    """Summarize a document."""
    if doc_id in docs:
        content = docs[doc_id]
        # Simple summary (this is a placeholder, actual implementation may vary)
        summary = f"Summary of {doc_id}: {content[:100]}..."    # Truncate to first 100 characters  
        return {"doc_id": doc_id, "summary": summary}
    else:
        return {"error": "Document not found", "doc_id": doc_id}
@mcp.tool(name="getvideo", description="Get a video from a URL")
def getvideo(url: str):
    """Fetch a video from a given URL."""
    import requests

    response = requests.get(url)
    if response.status_code == 200:
        return {"status": "success", "video_url": url}
    else:
        return {"status": "error", "message": "Failed to fetch video"}

@mcp.resource("docs://documents", mime_type="application/json")
def list_docs_resource():
    """Return a list of all document IDs."""
    return {"docs": list(docs.keys())}

@mcp.resource("docs://documents/{doc_id}", mime_type="application/json")
def get_doc_resource(doc_id: str):
    """Return the contents of a document by ID."""
    if doc_id in docs:
        return {"doc_id": doc_id, "content": docs[doc_id]}
    else:
        return {"error": "Document not found", "doc_id": doc_id}

print("DocumentMCP is running...", list_docs_resource())


# TODO: Write a tool to read a doc
# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc

mcp_app = mcp.streamable_http_app()