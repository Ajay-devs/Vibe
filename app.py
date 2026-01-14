# =============================================================================
# V.I.B.E. - Visual Instruction Builder Engine
# Main Flask Application
# =============================================================================
# This is the main entry point for the V.I.B.E. web application.
# It handles routing, configuration, and serves the web pages.
# =============================================================================

from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv

# Import our custom modules
from utils.platform_knowledge import PLATFORMS, get_platform_info
from utils.openrouter_client import generate_prompt
from utils.prompt_templates import build_system_prompt

# Load environment variables from .env file (for API keys, secrets, etc.)
load_dotenv()

# =============================================================================
# Flask App Configuration
# =============================================================================

# Create the Flask application instance
app = Flask(__name__)

# Secret key for session management (will be used later for auth)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# =============================================================================
# Routes - Page Views
# =============================================================================

@app.route('/')
def index():
    """
    Home page - Now a single-page app with prompt generation
    """
    return render_template('index.html', platforms=PLATFORMS)


@app.route('/generate')
def generate_page():
    """
    Prompt Generation Page
    Shows platform selection cards and the project input form
    """
    return render_template('generate.html', platforms=PLATFORMS)


# =============================================================================
# Routes - API Endpoints
# =============================================================================

@app.route('/api/generate', methods=['POST'])
def api_generate_prompt():
    """
    API endpoint for generating optimized prompts
    
    Expects JSON body with:
    - platform: The selected AI platform (e.g., "bolt.new")
    - project_idea: User's project description
    - project_type: Type of project (web app, mobile, etc.)
    - tech_stack: Preferred technologies (optional)
    - complexity: Beginner/Intermediate/Advanced
    - requirements: Special requirements (optional)
    
    Returns JSON with:
    - success: Boolean indicating if generation succeeded
    - prompt: The generated optimized prompt
    - platform_info: Information about the selected platform
    """
    try:
        # Get the JSON data from the request
        data = request.get_json()
        
        # Validate required fields
        if not data.get('platform'):
            return jsonify({
                'success': False,
                'error': 'Please select a platform'
            }), 400
        
        if not data.get('project_idea'):
            return jsonify({
                'success': False,
                'error': 'Please enter your project idea'
            }), 400
        
        # Extract form data
        platform = data.get('platform')
        project_idea = data.get('project_idea')
        project_type = data.get('project_type', 'web app')
        tech_stack = data.get('tech_stack', '')
        complexity = data.get('complexity', 'intermediate')
        requirements = data.get('requirements', '')
        
        # Get platform-specific information
        platform_info = get_platform_info(platform)
        
        if not platform_info:
            return jsonify({
                'success': False,
                'error': f'Unknown platform: {platform}'
            }), 400
        
        # Build the system prompt with platform knowledge
        system_prompt = build_system_prompt(platform_info)
        
        # Generate the optimized prompt using our API client
        # (Currently using mock - will use real OpenRouter when API key is provided)
        generated_prompt = generate_prompt(
            platform=platform,
            platform_info=platform_info,
            project_idea=project_idea,
            project_type=project_type,
            tech_stack=tech_stack,
            complexity=complexity,
            requirements=requirements
        )
        
        return jsonify({
            'success': True,
            'prompt': generated_prompt,
            'platform_info': {
                'name': platform_info['name'],
                'best_for': platform_info['best_for'],
                'recommended_stack': platform_info['recommended_stack']
            }
        })
        
    except Exception as e:
        # Log the error (in production, use proper logging)
        print(f"Error generating prompt: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'An error occurred while generating your prompt. Please try again.'
        }), 500


@app.route('/api/platforms')
def api_get_platforms():
    """
    API endpoint to get all available platforms
    Used by the frontend to dynamically render platform cards
    """
    return jsonify({
        'success': True,
        'platforms': PLATFORMS
    })


# =============================================================================
# Error Handlers
# =============================================================================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors with a custom page"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors with a custom page"""
    return render_template('500.html'), 500


# =============================================================================
# Run the Application
# =============================================================================

if __name__ == '__main__':
    # Run in debug mode for development
    # Set debug=False in production!
    app.run(debug=True, port=5000)
