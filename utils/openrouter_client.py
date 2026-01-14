# =============================================================================
# V.I.B.E. - OpenRouter API Client (Mock Mode)
# =============================================================================
# This module handles communication with the OpenRouter API for prompt generation.
# Currently running in MOCK MODE for testing UI and logic.
# Set USE_MOCK_API = False and provide OPENROUTER_API_KEY to use real API.
# =============================================================================

import os
import requests
from utils.prompt_templates import build_optimized_prompt

# =============================================================================
# Configuration
# =============================================================================

# Toggle this to switch between mock and real API
USE_MOCK_API = True  # Set to False when ready to use real OpenRouter API

# OpenRouter API configuration
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY', '')

# Model to use for generation (Claude 3.5 Sonnet recommended)
DEFAULT_MODEL = "anthropic/claude-3.5-sonnet"


# =============================================================================
# Main Generation Function
# =============================================================================

def generate_prompt(platform, platform_info, project_idea, project_type, 
                   tech_stack, complexity, requirements):
    """
    Generate an optimized prompt for the specified AI coding platform.
    
    Args:
        platform (str): Platform ID (e.g., 'bolt', 'v0')
        platform_info (dict): Platform knowledge from platform_knowledge.py
        project_idea (str): User's project description
        project_type (str): Type of project (web app, mobile, etc.)
        tech_stack (str): User's preferred technologies
        complexity (str): Beginner/Intermediate/Advanced
        requirements (str): Special requirements
    
    Returns:
        str: The generated optimized prompt
    """
    if USE_MOCK_API:
        # Use mock generation for testing
        return _generate_mock_prompt(
            platform, platform_info, project_idea, 
            project_type, tech_stack, complexity, requirements
        )
    else:
        # Use real OpenRouter API
        return _generate_real_prompt(
            platform, platform_info, project_idea,
            project_type, tech_stack, complexity, requirements
        )


# =============================================================================
# Mock Generation (For Testing)
# =============================================================================

def _generate_mock_prompt(platform, platform_info, project_idea, project_type,
                         tech_stack, complexity, requirements):
    """
    Generate a mock prompt for testing without API calls.
    This demonstrates the structure of generated prompts.
    """
    # Use our template builder to create a structured prompt
    return build_optimized_prompt(
        platform_info=platform_info,
        project_idea=project_idea,
        project_type=project_type,
        tech_stack=tech_stack,
        complexity=complexity,
        requirements=requirements
    )


# =============================================================================
# Real API Generation (For Production)
# =============================================================================

def _generate_real_prompt(platform, platform_info, project_idea, project_type,
                         tech_stack, complexity, requirements):
    """
    Generate a prompt using the real OpenRouter API.
    Requires OPENROUTER_API_KEY environment variable.
    """
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY not set. Please add it to your .env file.")
    
    # Build the system prompt with platform expertise
    system_prompt = f"""You are an expert prompt engineer specializing in {platform_info['name']}.
Your task is to transform user project ideas into highly optimized prompts that will produce
the best results when used with {platform_info['name']}.

Platform Knowledge:
- Best for: {', '.join(platform_info['best_for'])}
- Recommended Stack: {', '.join(platform_info['recommended_stack'])}
- Limitations: {', '.join(platform_info['limitations'])}
- Best Practices: {', '.join(platform_info['best_practices'])}

Guidelines for generating prompts:
1. Structure the prompt clearly with sections
2. Include specific technical requirements
3. Mention the recommended tech stack
4. Add step-by-step implementation guidance
5. Include file structure suggestions
6. Add platform-specific tips
7. Keep it actionable and detailed"""

    # Build the user message
    user_message = f"""Please generate an optimized prompt for {platform_info['name']} based on:

Project Idea: {project_idea}

Project Type: {project_type}
Preferred Tech Stack: {tech_stack if tech_stack else 'Use platform defaults'}
Complexity Level: {complexity}
Special Requirements: {requirements if requirements else 'None specified'}

Generate a comprehensive, structured prompt that will produce excellent results on {platform_info['name']}.
Include clear sections for requirements, tech stack, file structure, and implementation steps."""

    # Make the API request
    try:
        response = requests.post(
            OPENROUTER_API_URL,
            headers={
                'Authorization': f'Bearer {OPENROUTER_API_KEY}',
                'Content-Type': 'application/json',
                'HTTP-Referer': 'http://localhost:5000',  # Required by OpenRouter
                'X-Title': 'V.I.B.E. Prompt Generator'
            },
            json={
                'model': DEFAULT_MODEL,
                'messages': [
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': user_message}
                ],
                'temperature': 0.7,
                'max_tokens': 2000
            },
            timeout=30
        )
        
        response.raise_for_status()
        result = response.json()
        
        # Extract the generated text from the response
        return result['choices'][0]['message']['content']
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {str(e)}")
    except (KeyError, IndexError) as e:
        raise Exception(f"Failed to parse API response: {str(e)}")
