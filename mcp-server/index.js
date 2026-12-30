#!/usr/bin/env node

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import axios from 'axios';


const SNOW_INSTANCE = process.env.SNOW_INSTANCE;
const SNOW_USERNAME = process.env.SNOW_USERNAME;
const SNOW_PASSWORD = process.env.SNOW_PASSWORD;
const SNOW_BASE_URL = `https://${SNOW_INSTANCE}/api/now`;

// Create axios instance with auth
const snowAPI = axios.create({
  baseURL: SNOW_BASE_URL,
  auth: {
    username: SNOW_USERNAME,
    password: SNOW_PASSWORD
  },
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  }
});

// Create MCP server
const server = new Server(
  {
    name: 'servicenow-config-assistant',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// List tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'test_connection',
        description: 'Test connection to ServiceNow instance',
        inputSchema: {
          type: 'object',
          properties: {},
        },
      },
      {
        name: 'query_table',
        description: 'Query any ServiceNow table',
        inputSchema: {
          type: 'object',
          properties: {
            table: {
              type: 'string',
              description: 'Table name (e.g., incident, sys_user, sys_db_object)'
            },
            query: {
              type: 'string',
              description: 'Encoded query string (optional)'
            },
            fields: {
              type: 'string',
              description: 'Comma-separated fields to return (optional)'
            },
            limit: {
              type: 'number',
              description: 'Maximum records to return (default 10)'
            }
          },
          required: ['table']
        },
      },
      {
        name: 'create_record',
        description: 'Create a new record in any ServiceNow table',
        inputSchema: {
          type: 'object',
          properties: {
            table: {
              type: 'string',
              description: 'Table name (e.g., incident, sn_risk_risk, sys_user)'
            },
            data: {
              type: 'object',
              description: 'JSON object with field names and values to set'
            }
          },
          required: ['table', 'data']
        },
      },
      {
        name: 'update_record',
        description: 'Update an existing record in any ServiceNow table',
        inputSchema: {
          type: 'object',
          properties: {
            table: {
              type: 'string',
              description: 'Table name (e.g., incident, sn_risk_risk, sys_user)'
            },
            sys_id: {
              type: 'string',
              description: 'Sys ID of the record to update'
            },
            data: {
              type: 'object',
              description: 'JSON object with field names and values to update'
            }
          },
          required: ['table', 'sys_id', 'data']
        },
      },
      {
        name: 'execute_action',
        description: 'Execute an action on a ServiceNow record — click a UI button, transition workflow state, set approval, or trigger a flow. Works across ITSM, IRM, GRC, Risk, Compliance, Audit, and TPRM.',
        inputSchema: {
          type: 'object',
          properties: {
            action: {
              type: 'string',
              description: 'invoke_ui_action, set_state, set_approval, or trigger_flow'
            },
            table: {
              type: 'string',
              description: 'Table name'
            },
            sys_id: {
              type: 'string',
              description: 'Sys ID of the record'
            },
            action_name: {
              type: 'string',
              description: 'UI button name for invoke_ui_action (must match sys_ui_action.name exactly, not the button label)'
            },
            state_name: {
              type: 'string',
              description: 'Friendly state name for set_state (resolved dynamically via sys_choice)'
            },
            state_value: {
              type: 'string',
              description: 'Raw integer state value for set_state (use instead of state_name when known)'
            },
            approval_state: {
              type: 'string',
              description: 'approved, rejected, or requested — for set_approval'
            },
            comments: {
              type: 'string',
              description: 'Comments to attach for set_approval'
            },
            close_notes: {
              type: 'string',
              description: 'Close notes for set_state'
            },
            close_code: {
              type: 'string',
              description: 'Close code for set_state'
            },
            work_notes: {
              type: 'string',
              description: 'Work notes for set_state'
            },
            flow_name: {
              type: 'string',
              description: 'Internal flow name for trigger_flow'
            },
            flow_inputs: {
              type: 'object',
              description: 'Input parameters for trigger_flow'
            }
          },
          required: ['action']
        },
      },
      {
        name: 'run_background_script',
        description: 'Run a server-side background script on the ServiceNow instance via the claude_actions/execute endpoint. Returns captured gs.print output and optional return value. Use dry_run to preview mutation tokens without executing.',
        inputSchema: {
          type: 'object',
          properties: {
            script: {
              type: 'string',
              description: 'Server-side script to execute (GlideScopedEvaluator). Use gs.print() for output and `return ...` for a structured return value.'
            },
            timeout_ms: {
              type: 'number',
              description: 'Execution timeout in milliseconds (default 30000)'
            },
            dry_run: {
              type: 'boolean',
              description: 'If true, scan the script for mutation tokens and return a preview without executing (default false)'
            }
          },
          required: ['script']
        },
      },
    ],
  };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  if (name === 'test_connection') {
    try {
      const response = await snowAPI.get('/table/sys_user', {
        params: {
          sysparm_limit: 1,
          sysparm_fields: 'sys_id,user_name'
        }
      });
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: true,
              message: 'Successfully connected to ServiceNow!',
              instance: SNOW_INSTANCE,
              user_count: response.data.result.length
            }, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: false,
              error: error.message,
              details: error.response?.data || 'No additional details'
            }, null, 2)
          }
        ]
      };
    }
  }

  if (name === 'query_table') {
    try {
      const params = {
        sysparm_limit: args.limit || 10
      };
      
      if (args.query) {
        params.sysparm_query = args.query;
      }
      
      if (args.fields) {
        params.sysparm_fields = args.fields;
      }
      
      const response = await snowAPI.get(`/table/${args.table}`, { params });
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: true,
              table: args.table,
              count: response.data.result.length,
              records: response.data.result
            }, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: false,
              error: error.message,
              details: error.response?.data || 'No additional details'
            }, null, 2)
          }
        ]
      };
    }
  }

  if (name === 'create_record') {
    try {
      const response = await snowAPI.post(`/table/${args.table}`, args.data);
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: true,
              message: 'Record created successfully',
              table: args.table,
              sys_id: response.data.result.sys_id,
              record: response.data.result
            }, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: false,
              error: error.message,
              details: error.response?.data || 'No additional details'
            }, null, 2)
          }
        ]
      };
    }
  }

  if (name === 'update_record') {
    try {
      const response = await snowAPI.patch(`/table/${args.table}/${args.sys_id}`, args.data);
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: true,
              message: 'Record updated successfully',
              table: args.table,
              sys_id: args.sys_id,
              record: response.data.result
            }, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: false,
              error: error.message,
              details: error.response?.data || 'No additional details'
            }, null, 2)
          }
        ]
      };
    }
  }

  if (name === 'execute_action') {
    try {
      // Note: uses full URL because snowAPI.baseURL is /api/now — scripted REST lives at /api/snc/...
      const response = await snowAPI.post(
        `https://${SNOW_INSTANCE}/api/snc/claude_actions/execute`,
        args
      );
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(response.data, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: false,
              error: error.message,
              details: error.response?.data || 'No additional details'
            }, null, 2)
          }
        ]
      };
    }
  }

  if (name === 'run_background_script') {
    const script = args.script;
    const timeout_ms = typeof args.timeout_ms === 'number' ? args.timeout_ms : 30000;
    const dry_run = args.dry_run === true;

    if (dry_run) {
      const mutationTokens = ['.insert(', '.update(', '.deleteRecord(', '.deleteMultiple(', '.setWorkflow(false)'];
      const found = mutationTokens.filter((t) => script.includes(t));
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: true,
              dry_run: true,
              would_execute: found.length === 0,
              mutation_tokens_found: found,
              script_length: script.length,
              timeout_ms
            }, null, 2)
          }
        ]
      };
    }

    try {
      const response = await snowAPI.post(
        `https://${SNOW_INSTANCE}/api/snc/claude_actions/execute`,
        { action: 'run_script', script, timeout_ms }
      );
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(response.data, null, 2)
          }
        ]
      };
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              success: false,
              error: error.message,
              details: error.response?.data || 'No additional details'
            }, null, 2)
          }
        ]
      };
    }
  }

  throw new Error(`Unknown tool: ${name}`);
});

// Start server
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('ServiceNow MCP Server running on stdio');
}

main().catch((error) => {
  console.error('Server error:', error);
  process.exit(1);
});
