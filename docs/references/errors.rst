==================================
Exceptions (``setuptools.errors``)
==================================

.. module:: setuptools.errors

When :doc:`extending Setuptools </userguide/extension>`, import exceptions
from :mod:`setuptools.errors` rather than ``distutils.errors``. This page
covers common exceptions for validating options and building extensions.

Command and setup errors
------------------------

.. exception:: SetupError

   An argument to ``setup()`` is invalid. For example, a validator for a
   custom keyword can raise this exception if the value has the wrong type.

.. exception:: OptionError

   A command option is invalid or conflicts with another option.

.. exception:: BaseError

   Base class for :exc:`SetupError` and :exc:`OptionError`. The compiler
   errors below do not inherit from this class.

Compiler errors
---------------

.. exception:: CCompilerError

   Base class for the compiler errors below. Catch this exception if your
   command handles these failures in the same way.

.. exception:: CompileError

   The compiler could not compile a source file.

.. exception:: LibError

   The compiler could not create a static library from object files.

.. exception:: LinkError

   The linker could not combine object files into an executable or a
   shared library.
