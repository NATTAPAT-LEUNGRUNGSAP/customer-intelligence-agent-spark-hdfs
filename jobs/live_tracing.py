"""Export each completed browser analysis to the configured Langfuse project."""
import json
import logging
import os

LOGGER = logging.getLogger(__name__)


def start_trace(trace_id, question, selection, country, model):
    if not os.environ.get('LANGFUSE_PUBLIC_KEY'):
        return None
    try:
        from langfuse import get_client
        return get_client().start_observation(
            name='web-agent', trace_context={'trace_id': trace_id},
            input={'question': question, 'time_selection': selection, 'country': country},
            metadata={'source': 'live-web', 'model': model},
        )
    except Exception:
        LOGGER.warning('Langfuse trace could not be started', exc_info=True)
        return None


def finish_trace(trace, result, error=None):
    if trace is None:
        return
    try:
        output = {key: result.get(key) for key in (
            'status', 'resolved_question', 'executed_sql', 'sql', 'message', 'explanation',
            'error', 'result', 'references', 'citations', 'review', 'attempts',
            'context_usage', 'context_plan', 'policy_trace', 'hook_trace', 'agent_trace',
            'result_contract', 'semantic_contract', 'analysis_transport', 'elapsed_seconds',
        ) if key in result}
        if error is not None:
            output.update(status='failed', error=str(error))
        trace.update(output=json.loads(json.dumps(output, ensure_ascii=False, default=str)),
                     level='ERROR' if output.get('status') == 'failed' else 'DEFAULT',
                     status_message=output.get('status'))
    except Exception:
        LOGGER.warning('Langfuse trace could not be updated', exc_info=True)
    finally:
        try:
            trace.end()
        except Exception:
            LOGGER.warning('Langfuse trace could not be ended', exc_info=True)
