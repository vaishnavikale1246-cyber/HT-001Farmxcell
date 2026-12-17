"""Background lifecycle management for the disease-detection model."""

import os
import threading
import time


_lock = threading.Lock()
_thread = None
_state = {
    'status': 'not_started',
    'warmupSeconds': None,
    'error': None,
}


def _warm_model():
    started_at = time.perf_counter()
    with _lock:
        _state.update(status='warming', warmupSeconds=None, error=None)

    try:
        from predict import warmup_model

        warmup_model()
    except Exception as error:  # The prediction endpoint still reports its own error.
        with _lock:
            _state.update(
                status='error',
                warmupSeconds=round(time.perf_counter() - started_at, 3),
                error=str(error)[:300],
            )
        return

    with _lock:
        _state.update(
            status='ready',
            warmupSeconds=round(time.perf_counter() - started_at, 3),
            error=None,
        )


def start_disease_model_warmup():
    """Start one daemon warm-up thread per Flask worker."""
    global _thread
    if os.environ.get('DISEASE_MODEL_PRELOAD', '1').strip().lower() in {'0', 'false', 'no'}:
        return False

    with _lock:
        if _thread is not None and _thread.is_alive():
            return False
        if _state['status'] == 'ready':
            return False
        _thread = threading.Thread(
            target=_warm_model,
            name='disease-model-warmup',
            daemon=True,
        )
        _thread.start()
    return True


def disease_model_status():
    with _lock:
        return dict(_state)
