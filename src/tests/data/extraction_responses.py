import json

get_all_extraction_fields_dict = json.loads(
    r"""[
  {
    "document_type_id": "4cab04c59a504cd6a30c0d2af5f9d7f7",
    "code": "da799a3389724058813bb0f997445f33",
    "name": "Full Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "a72abe0e183e4393a95bfdd51ac45b3c",
    "code": "2c5ed66933ed42d494c28f17d422061d",
    "name": "Table8 - Merged Cells at Data Level",
    "type": "table",
    "required": true,
    "order": 8,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "App Name",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "Drugs",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "File",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "City",
          "column_type": "string",
          "column_data": null
        }
      ]
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "date",
    "name": "Date",
    "type": "date",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "format": "%Y-%m-%d",
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "glElevation",
    "name": "GL Elevation",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "glElevationFromPlat",
    "name": "GL Elevation From Plat",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "verticalReference",
    "name": "Vertical Reference",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "kellyBushing",
    "name": "Kelly Bushing",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "magneticNorth",
    "name": "Magnetic North",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "gridConvergence",
    "name": "Grid Convergence",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "totalCorrection",
    "name": "Total Correction",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "northReference",
    "name": "North Reference",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "true",
        "magnetic",
        "grid",
        "assumed"
      ]
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "datum",
    "name": "Datum",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "wgs84 ",
        "nad27 ",
        "nad83 ",
        "ed50 ",
        "gd94 ",
        "itrf2008 ",
        "etrs89",
        "osgb36"
      ]
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "apiNumber",
    "name": "API Number",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "latitude",
    "name": "Latitude",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "longitude",
    "name": "Longitude",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "rigName",
    "name": "Rig Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "wellName",
    "name": "Well Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "leaseName",
    "name": "Lease Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "surveyCompany",
    "name": "Survey Company",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "surveyType",
    "name": "Survey Type",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "citingType",
    "name": "Citing Type",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "planned",
        "actual"
      ]
    }
  },
  {
    "document_type_id": "a5a33e8148f948e981501da0677d8a8f",
    "code": "SurveyData",
    "name": "Survey Data",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": [
          {
            "title": "MD",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "Incl",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "Azm",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "TVD",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          }
        ]
      }
    }
  },
  {
    "document_type_id": "153a0601efa942fa998ff7e9997a074b",
    "code": "ba377d7f19fa44338e43f7541c0912b7",
    "name": "name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "153a0601efa942fa998ff7e9997a074b",
    "code": "7a392ac79cec48149a9b06d75ee056d0",
    "name": "genai",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "result",
    "name": "result",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "ROW1",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "ROW2",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "ROW3",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "ROW4",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "ROW5",
          "column_type": "string",
          "column_data": null
        }
      ]
    }
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "Category-string",
    "name": "Category-string",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "sheet-checkmark",
    "name": "sheet-checkmark",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "results-table",
    "name": "results-table",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "COLUMN1",
          "column_type": "string",
          "column_data": null
        },
        {
          "title": "COLUMN2",
          "column_type": "string",
          "column_data": null
        }
      ]
    }
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "year",
    "name": "year",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "date",
    "name": "date",
    "type": "date",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "format": "%m/%d/%Y",
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "time",
    "name": "time",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "order",
    "name": "order",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "133e892c83074e6a9759858cd3af9353",
    "code": "9104aba2f29c47eaa28665a56292907c",
    "name": "geanai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "8a2ccb830ffb400ba2d4ead9b4cd3084",
    "code": "2a671367b7be4504b1099cc4a227a0dd",
    "name": "String1",
    "type": "string",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "8a2ccb830ffb400ba2d4ead9b4cd3084",
    "code": "9fc422b8192145bbadb4e1b765c2f8af",
    "name": "String2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "8a2ccb830ffb400ba2d4ead9b4cd3084",
    "code": "fcbc48a48b31416bb937856a064de3a2",
    "name": "String3",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "8a2ccb830ffb400ba2d4ead9b4cd3084",
    "code": "5167ea4af5b44295bd2aeffc08360da6",
    "name": "Checkbox1",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "8a2ccb830ffb400ba2d4ead9b4cd3084",
    "code": "bacc6ec739fc430aba8511b45f8f9315",
    "name": "Checkbox2",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "9af1870b561b45e8bbd5eae124909fa8",
    "code": "aa8c42bc562b467489b398e8dcd6ab6a",
    "name": "last name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "9af1870b561b45e8bbd5eae124909fa8",
    "code": "42532db8311e46d0874fccf34c55ce66",
    "name": "first name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "9af1870b561b45e8bbd5eae124909fa8",
    "code": "a1684821f1234cd485054a0892a5a2da",
    "name": "list of componies",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "1fcf8dde604f4dbaa417d43729a9f30c",
    "code": "54eaa54730e44bdbb5ae6f3f7373ea89",
    "name": "1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "48c1193dd28648c9a505eeb14a659cc7",
    "code": "ae512b138e30489d8f3fbc42a6e23d0d",
    "name": "1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "f2993804fe954ae79ecd5e1f7d9d7213",
    "code": "d77847039c5740a6abc620c4e733179f",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "f2993804fe954ae79ecd5e1f7d9d7213",
    "code": "087f53fe7fb04825b4321e49c684bd6c",
    "name": "genai2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "string_1",
    "name": "String 1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "string_2",
    "name": "String 2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "kv_pair_1",
    "name": "Key-Value Pair 1",
    "type": "dict",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "key_type": "string",
      "key_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      },
      "value_type": "string",
      "value_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "kv_pair_2",
    "name": "Key-Value Pair 2",
    "type": "dict",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "key_type": "string",
      "key_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      },
      "value_type": "string",
      "value_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "table_1",
    "name": "Table 1",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "Col1",
          "column_type": "string",
          "column_data": {
            "char_type": "numeric",
            "char_whitelist": null,
            "char_blacklist": null,
            "display_char_limit": null
          }
        },
        {
          "title": "Col2",
          "column_type": "string",
          "column_data": {
            "char_type": null,
            "char_whitelist": "12er",
            "char_blacklist": null,
            "display_char_limit": null
          }
        }
      ]
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "table_2",
    "name": "Table 2",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "Col1",
          "column_type": "string",
          "column_data": {
            "char_type": "numeric",
            "char_whitelist": null,
            "char_blacklist": null,
            "display_char_limit": null
          }
        },
        {
          "title": "Col2",
          "column_type": "string",
          "column_data": {
            "char_type": null,
            "char_whitelist": "12er",
            "char_blacklist": null,
            "display_char_limit": null
          }
        }
      ]
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "checkbox_1",
    "name": "Checkbox 1",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "checkbox_2",
    "name": "Checkbox 2",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "enum_1",
    "name": "Enum 1",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "1",
        "qwerty",
        "abc"
      ]
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "enum_2",
    "name": "Enum 2",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "1",
        "qwerty",
        "abc"
      ]
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "string_list_1",
    "name": "String list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": "numeric",
        "char_whitelist": null,
        "char_blacklist": "125",
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "string_list_2",
    "name": "String list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": "numeric",
        "char_whitelist": null,
        "char_blacklist": "125",
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "kv_pair_list_1",
    "name": "Key-Value Pair list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": "qwerty",
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": "alphabetic",
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "kv_pair_list_2",
    "name": "Key-Value Pair list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": "qwerty",
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": "alphabetic",
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "table_list_1",
    "name": "Table list 1",
    "type": "list",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": [
          {
            "title": "Col1",
            "column_type": "string",
            "column_data": {
              "char_type": "numeric",
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "Col2",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": "12er",
              "char_blacklist": null,
              "display_char_limit": null
            }
          }
        ]
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "table_list_2",
    "name": "Table list 2",
    "type": "list",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": [
          {
            "title": "Col1",
            "column_type": "string",
            "column_data": {
              "char_type": "numeric",
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "Col2",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": "12er",
              "char_blacklist": null,
              "display_char_limit": null
            }
          }
        ]
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "checkbox_list_1",
    "name": "Checkbox list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "checkmark",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "checkbox_list_2",
    "name": "Checkbox list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "checkmark",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "enum_list_1",
    "name": "Enum list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "enum",
      "base_type_data": {
        "options": [
          "f",
          "n",
          "m"
        ]
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "enum_list_2",
    "name": "Enum list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "enum",
      "base_type_data": {
        "options": [
          "f",
          "n",
          "m"
        ]
      }
    }
  },
  {
    "document_type_id": "6c275c4afbbd4e3b83f5d1614f61bdb3",
    "code": "582120f22dd6418f8a4c5ed8e5e2d875",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "0bc7c666a96b446c9e0c622a819c4086",
    "code": "13c4d1a20ce84a30b0e804b4ab980ff3",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "58b5f8a9450f486b9386ad50046053d0",
    "code": "76a7bacfee1840af9d5ad280031b7454",
    "name": "a",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "58b5f8a9450f486b9386ad50046053d0",
    "code": "e0f25bcf6d534e6b90fd1e656e85be4e",
    "name": "b",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "string_1",
    "name": "String 1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "string_2",
    "name": "String 2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "kv_pair_1",
    "name": "Key-Value Pair 1",
    "type": "dict",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "key_type": "string",
      "key_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      },
      "value_type": "string",
      "value_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "kv_pair_2",
    "name": "Key-Value Pair 2",
    "type": "dict",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "key_type": "string",
      "key_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      },
      "value_type": "string",
      "value_data": {
        "char_type": "alphabetic",
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "table_1",
    "name": "Table 1",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "Col1",
          "column_type": "string",
          "column_data": {
            "char_type": "numeric",
            "char_whitelist": null,
            "char_blacklist": null,
            "display_char_limit": null
          }
        },
        {
          "title": "Col2",
          "column_type": "string",
          "column_data": {
            "char_type": null,
            "char_whitelist": "12er",
            "char_blacklist": null,
            "display_char_limit": null
          }
        }
      ]
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "table_2",
    "name": "Table 2",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": [
        {
          "title": "Col1",
          "column_type": "string",
          "column_data": {
            "char_type": "numeric",
            "char_whitelist": null,
            "char_blacklist": null,
            "display_char_limit": null
          }
        },
        {
          "title": "Col2",
          "column_type": "string",
          "column_data": {
            "char_type": null,
            "char_whitelist": "12er",
            "char_blacklist": null,
            "display_char_limit": null
          }
        }
      ]
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "checkbox_1",
    "name": "Checkbox 1",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "checkbox_2",
    "name": "Checkbox 2",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "enum_1",
    "name": "Enum 1",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "1",
        "qwerty",
        "abc"
      ]
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "enum_2",
    "name": "Enum 2",
    "type": "enum",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "options": [
        "1",
        "qwerty",
        "abc"
      ]
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "string_list_1",
    "name": "String list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": "numeric",
        "char_whitelist": null,
        "char_blacklist": "125",
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "string_list_2",
    "name": "String list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": "numeric",
        "char_whitelist": null,
        "char_blacklist": "125",
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "kv_pair_list_1",
    "name": "Key-Value Pair list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": "qwerty",
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": "alphabetic",
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "kv_pair_list_2",
    "name": "Key-Value Pair list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": "qwerty",
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": "alphabetic",
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "table_list_1",
    "name": "Table list 1",
    "type": "list",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": [
          {
            "title": "Col1",
            "column_type": "string",
            "column_data": {
              "char_type": "numeric",
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "Col2",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": "12er",
              "char_blacklist": null,
              "display_char_limit": null
            }
          }
        ]
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "table_list_2",
    "name": "Table list 2",
    "type": "list",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": [
          {
            "title": "Col1",
            "column_type": "string",
            "column_data": {
              "char_type": "numeric",
              "char_whitelist": null,
              "char_blacklist": null,
              "display_char_limit": null
            }
          },
          {
            "title": "Col2",
            "column_type": "string",
            "column_data": {
              "char_type": null,
              "char_whitelist": "12er",
              "char_blacklist": null,
              "display_char_limit": null
            }
          }
        ]
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "checkbox_list_1",
    "name": "Checkbox list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "checkmark",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "checkbox_list_2",
    "name": "Checkbox list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "checkmark",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "enum_list_1",
    "name": "Enum list 1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "enum",
      "base_type_data": {
        "options": [
          "f",
          "n",
          "m"
        ]
      }
    }
  },
  {
    "document_type_id": "67758d6dc4c2490a94fc32de2ca758e8",
    "code": "enum_list_2",
    "name": "Enum list 2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "enum",
      "base_type_data": {
        "options": [
          "f",
          "n",
          "m"
        ]
      }
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "SSN",
    "name": "Employee SSN",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployerName",
    "name": "Employer Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployerStreet",
    "name": "Employer Address",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployerCity",
    "name": "Employer City",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployerState",
    "name": "Employer State",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployerZipCode",
    "name": "Employer Zip Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeFirstName",
    "name": "Employee First Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeMI",
    "name": "Employee MI",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeLastName",
    "name": "Employee Last Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeStreet",
    "name": "Employee Address",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeCity",
    "name": "Employee City",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeState",
    "name": "Employee State",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EmployeeZipCode",
    "name": "Employee Zip Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "JobTitlePosition",
    "name": "Job Title/Position",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "PeriodBeginDate",
    "name": "Period Begin Date",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "PeriodEndDate",
    "name": "Period End Date",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "CheckDate",
    "name": "Check Date",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "PayFrequency",
    "name": "Pay Frequency",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "GrossEarningsCurrent",
    "name": "Gross Earnings Current",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "GrossEarningsYTD",
    "name": "Gross Earnings YTD",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "EarningsTable",
    "name": "Earnings Data",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "07b1dc57c701447d891954ae3a0cd13c",
    "code": "DeductionsTables",
    "name": "Deductions Data",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "fed76c5d5c4649d688ddd771b93260af",
    "code": "2b95a646c5084f25af0e41f387531e3f",
    "name": "Signature 4",
    "type": "checkmark",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "fed76c5d5c4649d688ddd771b93260af",
    "code": "4849415df8294aa4a912c01cbf7ca8e1",
    "name": "SIgnature 5",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "checkmark",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "79a338e3fac245738794c90cbdc8229e",
    "name": "field1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "a0083818837a468fa7cc533c74cac496",
    "name": "geansi1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "eb66fa4b5722463c85f6fd88054add40",
    "name": "genai2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "aad2930dd86148a7afc8e62605080d64",
    "name": "genai3",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "669010199fc94a67bb011a314a179400",
    "name": "genai4",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "8e359180e843497fb942aeb55acd832a",
    "name": "genai5",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "221fc1689de14b90ad64273e7facc6ec",
    "code": "31ac022655074937aded0df2f03e2d9c",
    "name": "genai6",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "2422082051cc4091a8bbbbe8ac10a1ac",
    "code": "dac4b57a0460442586c9c1543ba8c477",
    "name": "Company Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "2422082051cc4091a8bbbbe8ac10a1ac",
    "code": "f5a994104205444fbd3d7a10923381e3",
    "name": "Contact Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "743b62b4f1684155822e6fecaa5259c8",
    "name": "Year",
    "type": "string",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "a7a2d57329e0467f98d6d9ad2506710e",
    "name": "Speciality",
    "type": "string",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "90a6d45d49c546cfaddc2715d1f5fff9",
    "name": "Type",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "e752f7a518754984b1ab218750f5d9f7",
    "name": "Joke",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "45c26f9ec22649ab902c88bec46a9c89",
    "name": "Another",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "7ddad0e5db5f4167b1110f2036625e66",
    "name": "Names in Uppercase",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "4ac47d8a0623497aadcfc1d86d6e0080",
    "name": "Country",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "a596fe5801d1406599238b709c1e6536",
    "code": "0bc64fa2cf6f428a8a13bc7aed12ecad",
    "name": "Year GenAI",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "576cd73e74d24c7faaf641981c2397ac",
    "code": "26ec6704a53448948b59148f06ee7d12",
    "name": "field1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "576cd73e74d24c7faaf641981c2397ac",
    "code": "97ecd91039e9466686687c180f229df1",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "4a92d499eb964666b918e7ca3f21c8ca",
    "code": "e8a8c71412984228b1c69e741aa432a2",
    "name": "field1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4a92d499eb964666b918e7ca3f21c8ca",
    "code": "47c2786c2c064ef98e10f31b642cb04d",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "9bffdf5dab0e48fea2191a5ebf659f79",
    "code": "e91f5ce812db4bdeaaae79be75e6fc36",
    "name": "f1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "9bffdf5dab0e48fea2191a5ebf659f79",
    "code": "e552864dc6614a548fdff126fffe8077",
    "name": "f2",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "9bffdf5dab0e48fea2191a5ebf659f79",
    "code": "9f9a2c740754479eb751c2e5249bf258",
    "name": "t1",
    "type": "table",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": []
    }
  },
  {
    "document_type_id": "4f5ce8ef979b446b9c430ca72d7d9ce9",
    "code": "215b28ce689a4a2cad4dbb41f95667b8",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "706f6b7e7b824170b2a4164480cab03c",
    "code": "632aa1446f54495186341a4b8fed2f81",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "f998a9d18a484ad5a9f9a58bb0a66648",
    "code": "1e9cbe31999c466983f4ffdb207a676b",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "71ece7d92fad4b3d8ad278bd463c3133",
    "code": "8910a4e77e744a6d90856f1ab7df64a5",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "71ece7d92fad4b3d8ad278bd463c3133",
    "code": "f9c70b62fab345298304b5d49707eae3",
    "name": "genai2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "5abcbfc98352441a8f9b51ab1613c755",
    "code": "3313885218594f9e976984cfb71fbaa9",
    "name": "geanai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "7b2fcd77fb99490daa4fdae708f37abd",
    "code": "tables",
    "name": "Tables",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": []
      }
    }
  },
  {
    "document_type_id": "7b2fcd77fb99490daa4fdae708f37abd",
    "code": "paragraphs",
    "name": "Paragraphs",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "7b2fcd77fb99490daa4fdae708f37abd",
    "code": "kv_pairs_list",
    "name": "Key-value pairs",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "7b2fcd77fb99490daa4fdae708f37abd",
    "code": "titles",
    "name": "Titles",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "7b2fcd77fb99490daa4fdae708f37abd",
    "code": "figures",
    "name": "Figures",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "8674fe4dacf44070a47f4de5daff7331",
    "code": "fe6acd1d095841d9815618049a4be6e6",
    "name": "Technology",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "8674fe4dacf44070a47f4de5daff7331",
    "code": "d0b9cba6522c4064be98822471ab6f0a",
    "name": "World",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "DocumentNumber",
    "name": "Document Number",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "DocumentTitle",
    "name": "Document Title",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "Target",
    "name": "Target",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "ProteinClassification",
    "name": "Protein Classification",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "Figures",
    "name": "Figures",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "Tables",
    "name": "Tables",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": []
      }
    }
  },
  {
    "document_type_id": "3b55a3cf221a462386fa7ff46ca52722",
    "code": "Paragraphs",
    "name": "Paragraphs",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "a6e56ff8730e4da696d0e67ec85ff24e",
    "code": "tables_list",
    "name": "Tables",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "table",
      "base_type_data": {
        "columns": []
      }
    }
  },
  {
    "document_type_id": "a6e56ff8730e4da696d0e67ec85ff24e",
    "code": "kv_pairs_list",
    "name": "Key-value pairs",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "a6e56ff8730e4da696d0e67ec85ff24e",
    "code": "text_list",
    "name": "Paragraphs",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "a6e56ff8730e4da696d0e67ec85ff24e",
    "code": "titles_list",
    "name": "Titles",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "99369d4ff57d4663bce4c024ea28f978",
    "code": "30def13b33cf4401abdb4b17edf10de9",
    "name": "summary",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "d31c98fabc234058aba1f0887602750b",
    "code": "322f03dc6198412eb069e88ae32caea1",
    "name": "name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "d31c98fabc234058aba1f0887602750b",
    "code": "efb25a4c768f4930895fd7b14b738a3a",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "d31c98fabc234058aba1f0887602750b",
    "code": "fe6247bfbd59443c9cc7e8c10ed4becc",
    "name": "genai2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "f5503d0270e74f6e99c8bda5def34945",
    "code": "62ccc22f8c5c46809bc199381b1887b4",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "dd33c050c458424fb03593a82f7bb86f",
    "code": "81210cd6179444a8bb3a4bab1ab9ab0d",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "53b80e7a2c764c19af54c435c19acee0",
    "code": "eb92af29044b4bfb870ee7b84726c2aa",
    "name": "New Field2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "53b80e7a2c764c19af54c435c19acee0",
    "code": "33c2ea71048542738e932a733bc6b875",
    "name": "New Field",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": []
    }
  },
  {
    "document_type_id": "53b80e7a2c764c19af54c435c19acee0",
    "code": "7b3212911e8d4867aacc1554b8634032",
    "name": "New Field1",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "string",
      "base_type_data": {
        "char_type": null,
        "char_whitelist": null,
        "char_blacklist": null,
        "display_char_limit": null
      }
    }
  },
  {
    "document_type_id": "53b80e7a2c764c19af54c435c19acee0",
    "code": "93949a205c38487abf353b1a02838e92",
    "name": "12",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": []
    }
  },
  {
    "document_type_id": "53b80e7a2c764c19af54c435c19acee0",
    "code": "7e5dc4e029bf4b8ebcf7738263d61d27",
    "name": "21",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": []
    }
  },
  {
    "document_type_id": "53b80e7a2c764c19af54c435c19acee0",
    "code": "1db6258838a1476f9d88e002b0096e41",
    "name": "212",
    "type": "table",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "columns": []
    }
  },
  {
    "document_type_id": "a08aea7672fd4a76866f94b88e2074b9",
    "code": "1e46d65159bc4cd3bbcfb7db877e6d3b",
    "name": "technology",
    "type": "string",
    "required": true,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a08aea7672fd4a76866f94b88e2074b9",
    "code": "ae49661fc5f649adaadadb4898e3296b",
    "name": "world",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a745ed0d066b4b9f84a2bc2fb1e8f8ed",
    "code": "95eb38ad61f547818b25edc27d1de07a",
    "name": "Issued By",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "1394cd30d35f4867a7c5443aaa058193",
    "code": "c49ec13effb8498ca0386828d51412a7",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "TaxYear",
    "name": "Tax Year",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerIdentificationNumber",
    "name": "EIN",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Employeessocialsecuritynumber",
    "name": "SSN",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerFullName",
    "name": "Employer Full Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerstreetLine1",
    "name": "Employer Street Line 1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerstreetLine2",
    "name": "Employer Street Line 2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerCity",
    "name": "Employer City",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerState",
    "name": "Employer State",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployerZipCode",
    "name": "Employer Zip Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployeeFullName",
    "name": "Employee Full Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployeeStreetLine1",
    "name": "Employee Street Line 1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployeeStreetLine2",
    "name": "Employee Street Line 2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployeeCity",
    "name": "Employee City",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployeeState",
    "name": "Employee State",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "EmployeeZipCode",
    "name": "Employee Zip Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Wagestipsothercompensation",
    "name": "Wages Tips and Other Compensation",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Federalincometaxwithheld",
    "name": "Federal Income Tax Withheld",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Socialsecuritywages",
    "name": "Social Security Wages",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Socialsecuritytaxwithheld",
    "name": "Social Security Tax Withheld",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Medicarewagesandtips",
    "name": "Medicare Wages and Tips",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Medicaretaxwithheld",
    "name": "Medicare Tax Withheld",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "SocialSecurityTips",
    "name": "Social Security Tips",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Allocatedtips",
    "name": "Allocated Tips",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Dependentcarebenefits",
    "name": "Dependent Care Benefits",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Nonqualifiedplans",
    "name": "Non Qualified Plans",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12aCode",
    "name": "Box 12a Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12aAmount",
    "name": "Box 12a Amount",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12bCode",
    "name": "Box 12b Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12bAmount",
    "name": "Box 12b Amount",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12cCode",
    "name": "Box 12c Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12cAmount",
    "name": "Box 12c Amount",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12dCode",
    "name": "Box 12d Code",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "12dAmount",
    "name": "Box 12d Amount",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "StatutoryEmployee",
    "name": "Statutory Employee",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "RetirementPlan",
    "name": "Retirement Plan",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "ThirdPartysickpay",
    "name": "Third Party Sick Pay",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "Box14",
    "name": "Box 14 Other",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "4320b44bb6af4315bd66e5f8a1810e35",
    "code": "MultipleStates",
    "name": "Boxes 15-20 Multiple States",
    "type": "list",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "base_type": "dict",
      "base_type_data": {
        "key_type": "string",
        "key_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        },
        "value_type": "string",
        "value_data": {
          "char_type": null,
          "char_whitelist": null,
          "char_blacklist": null,
          "display_char_limit": null
        }
      }
    }
  },
  {
    "document_type_id": "80f2670dc2f145b194eb5008b46e87f8",
    "code": "562927b2b80f4b6fbf20d7119df8c66d",
    "name": "field1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "80f2670dc2f145b194eb5008b46e87f8",
    "code": "a7faaae609244f51a03fa336bb33fcbc",
    "name": "genai1",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "80f2670dc2f145b194eb5008b46e87f8",
    "code": "e845058b74f24c9ab679d556b0d2413b",
    "name": "genai2",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {}
  },
  {
    "document_type_id": "80f2670dc2f145b194eb5008b46e87f8",
    "code": "9a80177c7d7b4e209629f884e8708e7c",
    "name": "genai3",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "c1427326cfa24d3388dec2c42bda03f6",
    "name": "Passport number",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "12ebdbc9d74047d0b7a63cbf6f320f19",
    "name": "Surname",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "eae84dbae11045dba6109f38d85e1b45",
    "name": "Given Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "abad1f598a534fdd84cc931b1209ab62",
    "name": "Nationality",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "f1ffce4f33204c40ab22869c64d9db16",
    "name": "Date of birth",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "fe3ce54259b34b45b5b4615c616f2213",
    "name": "Place of birth",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "753b825f1a504f1f95b9611ee12e0b89",
    "name": "Date of issue",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "a102c84bb9d14dd4b841c111b4f545f7",
    "code": "6172103770014dccb6608fc29b62e019",
    "name": "Date of expiration",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "e1738d5d13374762a5308838a859cfe9",
    "name": "Card Number",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "02b9d9d6398c4a6e8ebebffea0934e72",
    "name": "Surname",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "2988eb17c60d402482a3f44e5e6799b9",
    "name": "Given Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "5c9b30e51a8d479781695fc49525560e",
    "name": "Nationality",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "8a8318ff80e44447a7fef21b9054c365",
    "name": "Sex",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "4918fccad66d4f56b3b94d662fd4ecda",
    "name": "Date of Birth",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "beb5fee862444fd39889defd43c943b0",
    "name": "Place of Birth",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "0b15de35af424c3283317e1ac6cb6db2",
    "name": "Date of Issue",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "3a4d03cd8ef74c2eab0afad47e0bea09",
    "code": "ee3ad3edd89845649531411cf8cdacb4",
    "name": "Date of Expiry",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "47ebc5753fc9491a863d1ab089b61895",
    "name": "Driver License Number",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "f74ba4921ca3436884df55f91a59e02c",
    "name": "Surname",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "7c815399a98f48b7bcae12709d6fd489",
    "name": "Given Name",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "cd425854eb4443cb83f2b947e40b1523",
    "name": "Date of Birth",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "88848748939f4e318ec638df86300633",
    "name": "Date of Issue",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "1b848c2c0da24272b9f65dc2f188f71e",
    "name": "Date of Expiry",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "553c91e1d6be4e85a4d36eb769fb2c3d",
    "name": "Address",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "51476acbefd54ce6b41234d7cce4ca96",
    "name": "Class",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "18ecb9d97e324105808f1e0e1be2d3f3",
    "name": "Endorsements",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "240bea3da98841db8a70e980b254e3ae",
    "name": "Restrictions",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "273e60209b8c43cbae06c9c037df9839",
    "name": "Sex",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  },
  {
    "document_type_id": "552ac4313a064499bac666592016cd34",
    "code": "e0feca91788e4206b457574cd4e8b0ff",
    "name": "Eyes",
    "type": "string",
    "required": false,
    "order": 0,
    "confidential": false,
    "read_only": false,
    "description": {
      "char_type": null,
      "char_whitelist": null,
      "char_blacklist": null,
      "display_char_limit": null
    }
  }
]
"""
)
