/* This module makes AJAX request to generate insult */

var ajax = require('pebblejs/lib/ajax');

var AUTOINSULT_URL = 'https://autoinsult.com/scripts/webinsult.server.php?xajax=generate_insult&xajaxargs[]=';

// Making module into an object so other modules can import it via require().
var insult = {
  // Generates insult of a given type and passes it to callback function.
  generateInsult: function(i_iInsultType, i_fCallBackFunction) {
    switch (i_iInsultType) {
      case 0:
      case 1:
      case 2:
      case 3:
        ajax(
          {
            url: AUTOINSULT_URL + i_iInsultType
          },

          // On success, parse XML string and pass it to callback function.
          function(data) {
            data = data.substring(data.indexOf('[CDATA[') + 7);
            data = data.substring(0, data.indexOf(']]'));
            i_fCallBackFunction(data);
          },

          // On error, pass error message to callback function.
          function(error) {
            i_fCallBackFunction('Insult failed: ' + error);
          }
        );
        break;
      case 4:
        ajax(
          {
            url: 'https://api.whatdoestrumpthink.com/api/v1/quotes/random'
          },

          // On success, parse JSON string and pass it to callback function.
          function(data) {
            data = JSON.parse(data).message;
            i_fCallBackFunction(data);
          },

          // On error, pass error message to callback function.
          function(error) {
            i_fCallBackFunction('Insult failed: ' + error);
          }
        );
        break;
    }
  }
};

module.exports = insult;
