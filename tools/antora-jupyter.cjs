const jupyter = require('@course-data/antora-jupyter/src/jupyter.js')

// Antora calls zero-arity functions without options. The course module's
// register(args = {}) needs the playbook's include list and renderer version.
module.exports.register = function ({ config }) {
  jupyter.register.call(this, { config })
}
