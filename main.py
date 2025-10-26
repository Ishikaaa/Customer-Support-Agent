"""
Main IT Support Assistant Application
Processes tickets and generates AI-powered responses using FAISS and Gemini
"""

import os
import textwrap
from typing import List
from datetime import datetime

import faiss
from sentence_transformers import SentenceTransformer
import pandas as pd
import google.generativeai as genai

from data.tickets_db import get_ticket
from config.config_file import *
from utils.preprocessing import load_faiss_index, load_metadata

def load_embedding_model(model_name=EMBEDDING_MODEL_NAME):
    """
    Load sentence transformer model for embeddings
    """
    return SentenceTransformer(model_name)

def search_faiss(query, top_k=TOP_K):
    """
    Search FAISS index for relevant knowledge base chunks
    """
    index = load_faiss_index()
    meta = load_metadata()
    model = load_embedding_model()
    q_emb = model.encode([query], convert_to_numpy=True)
    distances, indices = index.search(q_emb, top_k)
    results = []
    for idx in indices[0]:
        if idx < len(meta):
            results.append(meta[idx]["text"])
    return results

def synthesize_answer_with_gemini(ticket, kb_snippets):
    """
    Generate answer using Gemini AI based on ticket and KB snippets
    """
    genai.configure(api_key=GEMINI_API_KEY)
    
    # Format ticket data
    ticket_data = f"""
Short Description: {ticket['short_description']}
Long Description: {ticket['long_description']}
"""
    
    # Format knowledge base data
    kb_data = "\n\n---\n".join([f"KB Snippet {i+1}:\n{snippet}" for i, snippet in enumerate(kb_snippets)])
    
    # Create structured prompt
    prompt = f"""
You are an intelligent IT support assistant helping to resolve customer issues.

Knowledge Base Context:
{kb_data}

User Ticket Info:
{ticket_data}

Based on the above information, provide a helpful and structured response in the following format:

## Summary
[Brief overview of what the customer is experiencing]

## Root Causes
• [Likely cause #1]
• [Likely cause #2]
[Add more if applicable]

## Solution Steps
1. [First step from knowledge base]
2. [Second step from knowledge base]
3. [Additional steps if applicable]

Provide a clear, professional, and actionable response. Use the exact format above with ## for section headers and bullet points/numbered lists for content.
"""
    
    model = genai.GenerativeModel(GEMINI_MODEL)
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": GEMINI_TEMPERATURE,
            "max_output_tokens": GEMINI_MAX_TOKENS,
        }
    )
    return response.text.strip()

def fallback_answer(ticket, kb_snippets):
    """
    Generate fallback answer when Gemini is unavailable
    """
    summary = f"Short: {ticket['short_description']}\n\nDetails: {ticket['long_description']}\n"
    kb_text = "\n\n".join([f"KB Snippet {i+1}:\n{textwrap.fill(s[:800], width=120)}" for i, s in enumerate(kb_snippets)])
    suggestion = (
        "\n\nSuggested Next Steps:\n"
        "1. Try the relevant KB steps above.\n"
        "2. If credentials/MFA are involved, ask the user to reset MFA and confirm.\n"
        "3. If remote connectivity (VPN) issues, ask for logs and time-of-disconnect.\n"
    )
    return f"{summary}\nRelevant KB snippets:\n{kb_text}\n\n{suggestion}"

def save_feedback_to_excel(ticket_id, ticket_short_desc, answer, rating, feedback):
    """
    Save user feedback to Excel file
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    data = {
        'Connection Time': [timestamp],
        'Ticket Number': [ticket_id],
        'Ticket Short Description': [ticket_short_desc],
        'Gemini Generated Answer': [answer],
        'User Rating': [rating],
        'User Feedback': [feedback]
    }
    
    df = pd.DataFrame(data)
    excel_file = EXCEL_LOG_FILE
    
    # Append to existing file or create new
    if os.path.exists(excel_file):
        existing_df = pd.read_excel(excel_file)
        df = pd.concat([existing_df, df], ignore_index=True)
    
    df.to_excel(excel_file, index=False)
    print(f"\nFeedback saved to {excel_file}")

def main():
    print("=== IT Support Assistant (FAISS + KB) ===\n")
    
    while True:
        ticket_id = input("\nEnter Ticket ID (e.g. TKT-101) or 'quit' to exit: ").strip()
        
        if ticket_id.lower() == 'quit':
            print("Thank you for using IT Support Assistant!")
            break
        
        ticket = get_ticket(ticket_id)
        if not ticket:
            print(f"No ticket found with ID: {ticket_id}")
            continue

        print(f"\nFound ticket: {ticket_id} | {ticket['short_description']} (status: {ticket['status']})")
        query = f"{ticket['short_description']}\n\n{ticket['long_description']}"

        try:
            kb_snippets = search_faiss(query, top_k=TOP_K)
        except Exception as e:
            print("Error searching FAISS index:", e)
            continue

        print(f"Top {len(kb_snippets)} KB results retrieved.\n")

        try:
            print("Generating final answer...")
            answer = synthesize_answer_with_gemini(ticket, kb_snippets)
            print("\n--- GENERATED RESPONSE ---\n")
            print(answer)
        except Exception as e:
            print(f"Gemini call failed; using fallback synthesis. Error: {e}")
            answer = fallback_answer(ticket, kb_snippets)
            print("\n--- SYNTHESIZED RESPONSE (FALLBACK) ---\n")
            print(answer)
        
        # Ask for rating
        print("\n" + "="*60)
        while True:
            try:
                rating = int(input("Please rate the response (1-5, where 5=best and 1=bad): ").strip())
                if 1 <= rating <= 5:
                    break
                else:
                    print("Please enter a rating between 1 and 5.")
            except ValueError:
                print("Please enter a valid number between 1 and 5.")
        
        # Ask for feedback
        feedback = input("\nPlease provide your feedback (or press Enter to skip): ").strip()
        if not feedback:
            feedback = "No feedback provided"
        
        # Save to Excel
        save_feedback_to_excel(
            ticket_id=ticket_id,
            ticket_short_desc=ticket['short_description'],
            answer=answer,
            rating=rating,
            feedback=feedback
        )
        
        print("\n" + "="*60)

if __name__ == "__main__":
    main()

