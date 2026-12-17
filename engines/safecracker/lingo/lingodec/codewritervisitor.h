/*
 * This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.
 */

#ifndef SAFECRACKER_LINGODEC_CODEWRITERVISITOR_H
#define SAFECRACKER_LINGODEC_CODEWRITERVISITOR_H

#include "./ast.h"

namespace SafecrackerLingoDec {

class CodeWriterVisitor: public SafecrackerLingoDec::NodeVisitor {
public:
	CodeWriterVisitor(bool dotSyntax, bool sum, const Common::String &lineEnding = "\n", const Common::String &indentation = "  ")
		: _dot(dotSyntax), _sum(sum), _lineEnding(lineEnding), _indentation(indentation) {}
	virtual ~CodeWriterVisitor() {}
	virtual void visit(const SafecrackerLingoDec::HandlerNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ErrorNode& node) override;
	virtual void visit(const SafecrackerLingoDec::CommentNode& node) override;
	virtual void visit(const SafecrackerLingoDec::NewObjNode& node) override;
	virtual void visit(const SafecrackerLingoDec::LiteralNode& node) override;
	virtual void visit(const SafecrackerLingoDec::IfStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::EndCaseNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ObjCallNode& node) override;
	virtual void visit(const SafecrackerLingoDec::PutStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::TheExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::BinaryOpNode& node) override;
	virtual void visit(const SafecrackerLingoDec::CaseStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ExitStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::TellStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::WhenStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::CaseLabelNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ChunkExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::InverseOpNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ObjCallV4Node& node) override;
	virtual void visit(const SafecrackerLingoDec::OtherwiseNode& node) override;
	virtual void visit(const SafecrackerLingoDec::MemberExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ObjPropExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::PlayCmdStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ThePropExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::MenuPropExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::SoundCmdStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::SoundPropExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::AssignmentStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ExitRepeatStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::NextRepeatStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ObjBracketExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::SpritePropExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ChunkDeleteStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ChunkHiliteStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::RepeatWhileStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::MenuItemPropExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::ObjPropIndexExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::RepeatWithInStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::RepeatWithToStmtNode& node) override;
	virtual void visit(const SafecrackerLingoDec::SpriteWithinExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::LastStringChunkExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::SpriteIntersectsExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::StringChunkCountExprNode& node) override;
	virtual void visit(const SafecrackerLingoDec::VarNode& node) override;
	virtual void visit(const SafecrackerLingoDec::CallNode& node) override;
	virtual void visit(const SafecrackerLingoDec::BlockNode& node) override;
	virtual void visit(const SafecrackerLingoDec::NotOpNode& node) override;

	size_t lineWidth() const { return _lineWidth; }
	void indent();
	void unindent();
	void writeIndentation();
	void write(char c);
	void write(const Common::String& s);
	void writeLine();
	void writeLine(const Common::String& s);
	void write(SafecrackerLingoDec::Datum& datum);

public:
	Common::String _str;

private:
	bool _dot = false;
	bool _sum = false;
	Common::String _lineEnding;
	Common::String _indentation = "  ";
	bool _indentWritten = false;
	int _indent = 0;
	size_t _lineWidth = 0;
};

} // namespace SafecrackerLingoDec

#endif // SAFECRACKER_LINGODEC_CODEWRITERVISITOR_H
