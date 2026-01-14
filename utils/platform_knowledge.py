# =============================================================================
# V.I.B.E. - Platform Knowledge Base
# =============================================================================
# This module contains all the information about supported AI coding platforms.
# Each platform has specific strengths, recommended tech stacks, and best practices.
# This knowledge is used to generate optimized prompts for each platform.
# =============================================================================

# Dictionary of all supported AI coding platforms
# Each platform contains:
#   - id: Unique identifier (used in frontend/API)
#   - name: Display name
#   - description: Brief description of the platform
#   - best_for: What types of projects it excels at
#   - recommended_stack: Preferred technologies
#   - limitations: Known constraints or limitations
#   - best_practices: Tips for getting best results
#   - icon: CSS class for the icon (using Font Awesome)
#   - color: Brand/theme color for the platform card

PLATFORMS = {
    "bolt": {
        "id": "bolt",
        "name": "Bolt.new",
        "description": "AI-powered full-stack web app builder with instant deployment",
        "best_for": [
            "Full-stack web applications",
            "React/Vite projects",
            "Modern UI with Tailwind CSS",
            "Quick prototypes and MVPs"
        ],
        "recommended_stack": ["React", "Vite", "TypeScript", "Tailwind CSS", "Node.js"],
        "limitations": [
            "Works best with React ecosystem",
            "Limited backend complexity",
            "No native mobile support"
        ],
        "best_practices": [
            "Be specific about UI components needed",
            "Mention Tailwind CSS for styling",
            "Request TypeScript for better code quality",
            "Describe the data flow clearly"
        ],
        "icon": "fa-bolt",
        "color": "#6366f1"
    },
    
    "v0": {
        "id": "v0",
        "name": "v0.dev",
        "description": "Vercel's AI UI generator focused on React components",
        "best_for": [
            "UI components and design systems",
            "React/Next.js frontends",
            "Shadcn/ui styled components",
            "Landing pages and dashboards"
        ],
        "recommended_stack": ["React", "Next.js", "Tailwind CSS", "Shadcn/ui", "TypeScript"],
        "limitations": [
            "Frontend-focused only",
            "No backend generation",
            "Best for individual components"
        ],
        "best_practices": [
            "Describe visual appearance in detail",
            "Mention specific shadcn/ui components",
            "Include responsive behavior requirements",
            "Specify dark/light mode needs"
        ],
        "icon": "fa-palette",
        "color": "#000000"
    },
    
    "replit": {
        "id": "replit",
        "name": "Replit Agent",
        "description": "Multi-language AI coding assistant with cloud IDE",
        "best_for": [
            "Any programming language projects",
            "Python applications",
            "Node.js backends",
            "Learning and experimentation"
        ],
        "recommended_stack": ["Python", "Node.js", "JavaScript", "HTML/CSS", "Flask/Express"],
        "limitations": [
            "Shared hosting resources",
            "May need optimization for production",
            "Limited persistent storage on free tier"
        ],
        "best_practices": [
            "Specify the programming language clearly",
            "Mention framework preferences",
            "Be clear about dependencies needed",
            "Describe the project structure"
        ],
        "icon": "fa-terminal",
        "color": "#f26207"
    },
    
    "lovable": {
        "id": "lovable",
        "name": "Lovable",
        "description": "AI app builder with Supabase integration for full-stack apps",
        "best_for": [
            "Full-stack applications with auth",
            "Real-time features",
            "Database-driven apps",
            "Supabase-powered backends"
        ],
        "recommended_stack": ["React", "Supabase", "TypeScript", "Tailwind CSS", "PostgreSQL"],
        "limitations": [
            "Tightly coupled with Supabase",
            "React-focused frontend",
            "Learning curve for Supabase features"
        ],
        "best_practices": [
            "Mention if you need authentication",
            "Describe database tables/relationships",
            "Specify real-time requirements",
            "Include user roles if applicable"
        ],
        "icon": "fa-heart",
        "color": "#ec4899"
    },
    
    "cursor": {
        "id": "cursor",
        "name": "Cursor",
        "description": "AI-powered code editor based on VSCode",
        "best_for": [
            "Any language or framework",
            "Existing codebase modifications",
            "Complex refactoring",
            "Professional development workflows"
        ],
        "recommended_stack": ["Any language", "Any framework", "Git-based projects"],
        "limitations": [
            "Requires local development setup",
            "Desktop application only",
            "Need existing project context"
        ],
        "best_practices": [
            "Provide context about existing code",
            "Be specific about file locations",
            "Mention coding standards to follow",
            "Reference existing patterns in codebase"
        ],
        "icon": "fa-code",
        "color": "#22c55e"
    },
    
    "windsurf": {
        "id": "windsurf",
        "name": "Windsurf",
        "description": "AI pair programmer for collaborative coding",
        "best_for": [
            "Pair programming workflows",
            "Code reviews and improvements",
            "Debugging and optimization",
            "Learning new technologies"
        ],
        "recommended_stack": ["Any language", "Any framework", "Existing codebases"],
        "limitations": [
            "Best with existing code context",
            "Desktop/IDE integration needed"
        ],
        "best_practices": [
            "Describe the problem you're solving",
            "Mention performance requirements",
            "Specify coding style preferences",
            "Include error messages if debugging"
        ],
        "icon": "fa-wind",
        "color": "#0ea5e9"
    },
    
    "antigravity": {
        "id": "antigravity",
        "name": "Google Antigravity",
        "description": "Google's AI coding assistant with Firebase integration",
        "best_for": [
            "Firebase-powered applications",
            "Google Cloud integration",
            "Web applications",
            "Cloud functions and APIs"
        ],
        "recommended_stack": ["JavaScript/TypeScript", "Firebase", "Google Cloud", "React/Angular"],
        "limitations": [
            "Google ecosystem focused",
            "Firebase dependency for full features"
        ],
        "best_practices": [
            "Mention Firebase services needed (Auth, Firestore, etc.)",
            "Describe cloud function requirements",
            "Specify hosting preferences",
            "Include security rules if needed"
        ],
        "icon": "fa-google",
        "color": "#4285f4"
    },
    
    "firebase_studio": {
        "id": "firebase_studio",
        "name": "Firebase Studio",
        "description": "Firebase-first development environment",
        "best_for": [
            "Firebase applications",
            "Real-time databases",
            "Authentication flows",
            "Serverless functions"
        ],
        "recommended_stack": ["Firebase", "JavaScript", "React/Vue/Angular", "Cloud Functions"],
        "limitations": [
            "Firebase ecosystem only",
            "NoSQL database pattern",
            "Google Cloud billing for scale"
        ],
        "best_practices": [
            "Describe data structure for Firestore",
            "Mention authentication providers needed",
            "Specify real-time update requirements",
            "Include Firebase security rules"
        ],
        "icon": "fa-fire",
        "color": "#ffca28"
    },
    
    "tongyi": {
        "id": "tongyi",
        "name": "Alibaba Tongyi (Qwen)",
        "description": "Alibaba's AI coding assistant with enterprise features",
        "best_for": [
            "Enterprise applications",
            "Chinese language support",
            "Alibaba Cloud integration",
            "Large-scale systems"
        ],
        "recommended_stack": ["Java", "Python", "JavaScript", "Alibaba Cloud Services"],
        "limitations": [
            "Best for Alibaba Cloud ecosystem",
            "Some features in Chinese",
            "Enterprise-focused pricing"
        ],
        "best_practices": [
            "Specify Alibaba Cloud services if needed",
            "Mention language preferences (English/Chinese)",
            "Describe enterprise requirements",
            "Include scalability needs"
        ],
        "icon": "fa-cloud",
        "color": "#ff6a00"
    },
    
    "emergent": {
        "id": "emergent",
        "name": "Emergent",
        "description": "AI-powered code generation with natural language understanding",
        "best_for": [
            "Rapid prototyping",
            "Web applications",
            "Full-stack development",
            "Code generation from descriptions"
        ],
        "recommended_stack": ["JavaScript", "TypeScript", "React", "Node.js", "Python"],
        "limitations": [
            "Newer platform with evolving features",
            "Best for greenfield projects"
        ],
        "best_practices": [
            "Be detailed in your project description",
            "Specify the programming language clearly",
            "Mention framework and library preferences",
            "Describe the desired architecture"
        ],
        "icon": "fa-rocket",
        "color": "#a855f7"
    }
}


def get_platform_info(platform_id):
    """
    Get information about a specific platform by its ID
    
    Args:
        platform_id (str): The platform identifier (e.g., 'bolt', 'v0')
    
    Returns:
        dict: Platform information or None if not found
    """
    return PLATFORMS.get(platform_id)


def get_all_platforms():
    """
    Get all platforms as a list (useful for iteration in templates)
    
    Returns:
        list: List of all platform dictionaries
    """
    return list(PLATFORMS.values())


def get_platform_recommendations(project_type):
    """
    Get recommended platforms for a specific project type
    
    Args:
        project_type (str): Type of project (e.g., 'web app', 'mobile', 'api')
    
    Returns:
        list: Sorted list of recommended platforms for the project type
    """
    # Simple recommendation logic based on project type
    recommendations = {
        'web app': ['bolt', 'lovable', 'replit'],
        'mobile': ['replit', 'cursor', 'windsurf'],
        'api': ['replit', 'firebase_studio', 'antigravity'],
        'ui component': ['v0', 'bolt', 'cursor'],
        'full stack': ['bolt', 'lovable', 'replit'],
        'cli': ['replit', 'cursor', 'windsurf']
    }
    
    project_type_lower = project_type.lower()
    recommended_ids = recommendations.get(project_type_lower, ['bolt', 'replit', 'cursor'])
    
    return [PLATFORMS[pid] for pid in recommended_ids if pid in PLATFORMS]
