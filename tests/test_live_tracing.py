import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'jobs'))
from web_app import Application
from live_tracing import finish_trace


class LiveTracingTests(unittest.TestCase):
    def test_each_answer_status_is_exported_with_same_trace_id(self):
        for status in ('executed', 'clarification', 'failed'):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as directory:
                app = Application(None, {}, {'run_id':'test'}, 'fixture', 'unused', {}, directory)
                app.analysis = Mock(return_value={'status':status})
                span = Mock()
                with patch('web_app.start_trace', return_value=span) as start, \
                        patch('web_app.finish_trace') as finish:
                    result = app.query('Count orders in January 2011')
                self.assertEqual(start.call_args.args[0], result['trace_id'])
                self.assertEqual(finish.call_args.args[1]['status'], status)

    def test_telemetry_outage_does_not_escape(self):
        span = Mock()
        span.update.side_effect = RuntimeError('offline')
        finish_trace(span, {'status':'executed'})
        span.end.assert_called_once()
