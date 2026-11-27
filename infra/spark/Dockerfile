FROM apache/spark:4.1.3-scala2.13-java17-python3-r-ubuntu
USER root
RUN python3 -m pip install --no-cache-dir openpyxl==3.1.5 sqlglot==26.33.0 rdflib==7.1.4 pyshacl==0.30.1
RUN python3 -m pip install --no-cache-dir mcp==1.26.0
RUN python3 -m pip install --no-cache-dir 'langfuse>=4,<6'
USER 185
