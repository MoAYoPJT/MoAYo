import React from "react";
import { Card, Table } from "@chakra-ui/react";

export type AdminTableColumn<T> = {
  header: React.ReactNode | string;
  minW?: string;
  textAlign?: "start" | "center" | "end";
  cell: (row: T) => React.ReactNode;
};

export interface AdminTableProps<T> {
  data: T[];
  columns: AdminTableColumn<T>[];
  emptyText?: string;
  variant?: "line" | "outline";
}

function AdminTable<T>({
  data,
  columns,
  emptyText = "데이터가 없습니다.",
  variant = "outline",
}: AdminTableProps<T>) {
  if (!data || data.length === 0) {
    return (
      <Card.Root variant="elevated">
        <Table.Root variant={variant}>
          <Table.Header>
            <Table.Row>
              {columns.map((col, idx) => (
                <Table.ColumnHeader
                  key={idx}
                  minW={col.minW}
                  textAlign={col.textAlign}
                >
                  {col.header}
                </Table.ColumnHeader>
              ))}
            </Table.Row>
          </Table.Header>
          <Table.Body>
            <Table.Row>
              <Table.Cell
                colSpan={columns.length}
                textAlign="center"
                color="gray.500"
              >
                {emptyText}
              </Table.Cell>
            </Table.Row>
          </Table.Body>
        </Table.Root>
      </Card.Root>
    );
  }

  return (
    <Card.Root variant="elevated">
      <Table.Root variant={variant}>
        <Table.Header>
          <Table.Row>
            {columns.map((col, idx) => (
              <Table.ColumnHeader
                key={idx}
                minW={col.minW}
                textAlign={col.textAlign}
              >
                {col.header}
              </Table.ColumnHeader>
            ))}
          </Table.Row>
        </Table.Header>
        <Table.Body>
          {data.map((row, rIdx) => (
            <Table.Row key={rIdx} _hover={{ bg: "gray.50" }}>
              {columns.map((col, cIdx) => (
                <Table.Cell key={`${rIdx}-${cIdx}`} textAlign={col.textAlign}>
                  {col.cell(row)}
                </Table.Cell>
              ))}
            </Table.Row>
          ))}
        </Table.Body>
      </Table.Root>
    </Card.Root>
  );
}

export default AdminTable;
