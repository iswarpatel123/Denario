
import logging
import cmbagent.utils as cm_utils

logger = logging.getLogger(__name__)

# Save original function
original_get_model_config = cm_utils.get_model_config

def patched_get_model_config(model, api_keys):
    """
    Patched version of get_model_config that supports base_url from api_keys.
    """
    # Helper to check if api_keys is a KeyManager-like object or dict and get attribute/item
    def get_key(obj, key):
        if isinstance(obj, dict):
            return obj.get(key)
        else:
            return getattr(obj, key, None)
            
    config = original_get_model_config(model, api_keys)
    
    # Check if we have a base_url in api_keys
    # We expect api_keys to possibly be a dict with a "base_url" key
    # or a KeyManager object (though KeyManager doesn't standardly have base_url, 
    # we are modifying how we pass keys to cmbagent)
    
    base_url = get_key(api_keys, "base_url")
    
    if base_url:
        config["base_url"] = base_url
        logger.info(f"Using custom base_url for model {model}: {base_url}")
        
    return config

def apply_patches():
    logger.info("Applying patches to cmbagent...")
    cm_utils.get_model_config = patched_get_model_config
